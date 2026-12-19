#!/usr/bin/env node
// Render every ```mermaid block in the playbook with mmdc, so a broken diagram fails CI.
// Author: Animesh Kumar Dubey
//
// Usage:
//   node tools/render_mermaid.mjs            # render every block, report failures
//   node tools/render_mermaid.mjs --out DIR  # keep the SVGs in DIR (default: a temp dir)
//
// Environment:
//   MERMAID_JOBS      parallel renders (default 4)
//   PUPPETEER_CONFIG  puppeteer launch config for mmdc (default tools/puppeteer-config.json,
//                     which passes --no-sandbox for CI runners)
import { spawn } from "node:child_process";
import { mkdtempSync, mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SKIP_DIRS = new Set([".git", "node_modules", "site", "docs", ".venv", "tests", ".pytest_cache"]);
const MMDC = path.join(ROOT, "node_modules", ".bin", "mmdc");
const PUPPETEER_CONFIG = process.env.PUPPETEER_CONFIG || path.join(ROOT, "tools", "puppeteer-config.json");
const JOBS = Math.max(1, Number.parseInt(process.env.MERMAID_JOBS || "4", 10));

function markdownFiles(dir) {
  const found = [];
  for (const name of readdirSync(dir)) {
    const full = path.join(dir, name);
    const stat = statSync(full, { throwIfNoEntry: false });
    if (!stat) continue;
    if (stat.isDirectory()) {
      if (!SKIP_DIRS.has(name) && !name.startsWith(".")) found.push(...markdownFiles(full));
    } else if (name.endsWith(".md")) {
      found.push(full);
    }
  }
  return found.sort();
}

export function extractBlocks(text) {
  const blocks = [];
  const lines = text.split("\n");
  let current = null;
  lines.forEach((line, index) => {
    if (current === null && /^\s*```mermaid\s*$/.test(line)) {
      current = { line: index + 1, body: [] };
    } else if (current !== null && /^\s*```\s*$/.test(line)) {
      blocks.push({ line: current.line, source: current.body.join("\n") + "\n" });
      current = null;
    } else if (current !== null) {
      current.body.push(line);
    }
  });
  if (current !== null) blocks.push({ line: current.line, source: null });
  return blocks;
}

function render(input, output) {
  return new Promise((resolve) => {
    const child = spawn(MMDC, ["-q", "-i", input, "-o", output, "-p", PUPPETEER_CONFIG], {
      stdio: ["ignore", "pipe", "pipe"],
    });
    let stderr = "";
    child.stderr.on("data", (chunk) => (stderr += chunk));
    child.stdout.on("data", (chunk) => (stderr += chunk));
    child.on("close", (code) => resolve({ code, stderr }));
    child.on("error", (err) => resolve({ code: 1, stderr: String(err) }));
  });
}

async function main() {
  const outFlag = process.argv.indexOf("--out");
  const outDir = outFlag > -1 ? path.resolve(process.argv[outFlag + 1]) : mkdtempSync(path.join(tmpdir(), "mermaid-"));
  mkdirSync(outDir, { recursive: true });

  const jobs = [];
  const failures = [];
  for (const file of markdownFiles(ROOT)) {
    const rel = path.relative(ROOT, file);
    extractBlocks(readFileSync(file, "utf8")).forEach((block, n) => {
      if (block.source === null) {
        failures.push(`${rel}:${block.line}: mermaid block is never closed`);
        return;
      }
      const base = `${rel.replace(/[\\/]/g, "__").replace(/\.md$/, "")}--${n + 1}`;
      const input = path.join(outDir, `${base}.mmd`);
      writeFileSync(input, block.source);
      jobs.push({ rel, line: block.line, input, output: path.join(outDir, `${base}.svg`) });
    });
  }

  let next = 0;
  async function worker() {
    while (next < jobs.length) {
      const job = jobs[next++];
      const { code, stderr } = await render(job.input, job.output);
      if (code !== 0) {
        const reason = stderr.split("\n").filter(Boolean).slice(0, 4).join("\n    ");
        failures.push(`${job.rel}:${job.line}: diagram failed to render\n    ${reason}`);
      }
    }
  }
  await Promise.all(Array.from({ length: Math.min(JOBS, jobs.length || 1) }, worker));

  if (failures.length) {
    failures.sort().forEach((f) => console.error(f));
    console.error(`render_mermaid: ${failures.length} of ${jobs.length} diagram(s) failed`);
    process.exit(1);
  }
  console.log(`render_mermaid: ${jobs.length} diagram(s) rendered to ${outDir}`);
}

main();

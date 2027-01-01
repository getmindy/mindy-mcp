#!/usr/bin/env node
// Checks plugins/mindy before a release:
//   - every Mindy tool a skill names is in the live public catalog (names only: it does not
//     check that a tool takes or returns what the skill says)
//   - no copy carries a claim or tool count we have retired
//   - each skill's folder name matches its front matter
// Usage: node scripts/check-plugin.mjs [catalog.json]   (default: the live catalog)
import { readFileSync, readdirSync } from 'node:fs';

const ROOT = new URL('../plugins/mindy/', import.meta.url);
const CATALOG = 'https://getmindy.ai/api/mcp/catalog';
const read = (p) => readFileSync(new URL(p, ROOT), 'utf8');
const problems = [];

const arg = process.argv[2];
let catalog;
if (arg) {
  catalog = JSON.parse(readFileSync(arg, 'utf8'));
} else {
  const res = await fetch(CATALOG);
  if (!res.ok) throw new Error(`Could not read ${CATALOG}: HTTP ${res.status}`);
  catalog = await res.json();
}
const live = new Set();
(function walk(v) {
  if (Array.isArray(v)) v.forEach(walk);
  else if (v && typeof v === 'object') {
    if (typeof v.name === 'string') live.add(v.name);
    Object.values(v).forEach(walk);
  }
})(catalog);
if (!live.has('find_opportunities')) throw new Error('The catalog has no find_opportunities, so it was not read correctly.');

const BANNED = [/never makes? (things|anything) up/i, /grounded every time/i, /hand-verified/i, /\b\d+\+? (tools|live tools)\b/i, /guarantee/i, /\bconfirmed incumbent/i];
// Result fields and tool inputs a skill may name. They look like tool names but are not.
const FIELDS = new Set(['small_business_share', 'recipient_small_business_share', 'capable_depth', 'market_depth', 'grounded_incumbent', 'set_aside_share', 'family_places', 'prior_awards', 'newer_version', 'confirm_notice_id', 'notice_id']);
const files = ['README.md', '.claude-plugin/plugin.json'];
let named = 0;
const skillDirs = readdirSync(new URL('skills/', ROOT), { withFileTypes: true }).filter((d) => d.isDirectory());
for (const { name: dir } of skillDirs) {
  const path = `skills/${dir}/SKILL.md`;
  files.push(path);
  const text = read(path);
  const name = text.match(/^name: (.+)$/m)?.[1];
  if (name !== dir) problems.push(`${path}: front matter name "${name}" does not match its folder`);
  for (const [, tool] of text.matchAll(/`([a-z]+(?:_[a-z]+)+)`/g)) {
    if (FIELDS.has(tool)) continue;
    named++;
    if (!live.has(tool)) problems.push(`${path}: "${tool}" is not in the public tool catalog`);
  }
}
for (const f of files) for (const re of BANNED) {
  const hit = read(f).match(re);
  if (hit) problems.push(`${f}: retired claim "${hit[0]}"`);
}

if (problems.length) {
  console.error(problems.join('\n'));
  process.exit(1);
}
console.log(`OK: ${named} tool mentions, all in the catalog. ${files.length} files, no retired claims.`);

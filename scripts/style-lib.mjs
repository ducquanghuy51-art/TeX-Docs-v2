// Shared helpers for the TeX-Style tools (plan-002, P1): where the library is and what is in it.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const DEFAULT_LIBRARY = path.join(ROOT, 'TeX Packages', 'TeX-Style Packages', 'Library');

const RUNTIME = /(\.code\.tex|\.(sty|cls|def|lua))$/i;

export const isRuntimeFile = (name) => RUNTIME.test(name);

/** All files below dir (not directories, not dotfiles), as absolute paths, sorted. */
export function walk(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true })
    .filter((d) => !d.name.startsWith('.'))
    .flatMap((d) => (d.isDirectory() ? walk(path.join(dir, d.name)) : [path.join(dir, d.name)]))
    .sort();
}

const subdirs = (dir) => (fs.existsSync(dir)
  ? fs.readdirSync(dir, { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name).sort()
  : []);

/**
 * The projects of the library: core and styles/<name>.
 * A style that only has design/ is "planned": nothing to build or check yet.
 */
export function listProjects(library = DEFAULT_LIBRARY) {
  const projects = [];
  const planned = [];
  const core = path.join(library, 'core');
  if (fs.existsSync(core)) projects.push({ name: 'core', kind: 'core', dir: core });
  for (const name of subdirs(path.join(library, 'styles'))) {
    const dir = path.join(library, 'styles', name);
    if (fs.readdirSync(dir).every((entry) => entry === 'design')) planned.push(name);
    else projects.push({ name, kind: 'style', dir });
  }
  return { projects, planned };
}

/** Files a project installs: runtime files of src/ (plus build/unpacked, build/local) and src/assets/. */
export function installFiles(project) {
  const src = path.join(project.dir, 'src');
  const assets = path.join(src, 'assets') + path.sep;
  const seen = new Set();
  const out = [];
  const roots = [
    path.join(project.dir, 'build', 'unpacked'),
    path.join(project.dir, 'build', 'local'),
    src,
  ];
  for (const root of roots) {
    for (const f of walk(root)) {
      const base = path.basename(f);
      if (!(isRuntimeFile(base) || f.startsWith(assets))) continue;
      if (seen.has(base.toLowerCase())) continue;
      seen.add(base.toLowerCase());
      out.push(f);
    }
  }
  return out;
}

export function parseOptions(argv, spec) {
  const options = { ...spec, _: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (!arg.startsWith('--')) { options._.push(arg); continue; }
    const key = arg.slice(2).replace(/-(\w)/g, (_, c) => c.toUpperCase());
    if (!(key in spec)) throw new Error(`Unknown option: ${arg}`);
    if (typeof spec[key] === 'boolean') options[key] = true;
    else {
      const value = argv[i += 1];
      if (value === undefined) throw new Error(`Option ${arg} needs a value`);
      options[key] = typeof spec[key] === 'number' ? Number(value) : value;
    }
  }
  return options;
}

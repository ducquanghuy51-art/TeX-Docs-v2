#!/usr/bin/env node
import { DEFAULT_LIBRARY, installFiles, listProjects } from './style-lib.mjs';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');

const TEX_EXTS = new Set(['.sty', '.cls', '.def', '.lua']);
const COMPUTE_PACKAGES = [
  'core',
  'FuncCompute',
  'GeoCompute',
  'GraphCompute',
  'LinAlgCompute',
  'ProbCompute',
  'SeqCompute',
  'SetCompute',
  'StatCompute',
  'TrigCompute',
];

function parseArgs(argv) {
  const args = {
    dryRun: false,
    build: false,
    gate: false,
    includeTest: false,
    syncBuiltin: false,
    library: DEFAULT_LIBRARY,
    verbose: false,
    dest: path.join(os.homedir(), '.fasttex', 'packages'),
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--dry-run') args.dryRun = true;
    else if (a === '--build') args.build = true;
    else if (a === '--gate') args.gate = true;
    else if (a === '--release') {
      args.gate = true;
      args.build = true;
      args.syncBuiltin = true;
    } else if (a === '--include-test') args.includeTest = true;
    else if (a === '--sync-builtin') args.syncBuiltin = true;
    else if (a === '--verbose' || a === '-v') args.verbose = true;
    else if (a === '--dest' && argv[i + 1]) args.dest = path.resolve(argv[++i]);
    else if (a === '--library' && argv[i + 1]) args.library = path.resolve(argv[++i]);
    else if (a === '--help' || a === '-h') {
      console.log(`Usage: node scripts/sync-packages.mjs [options]
  --dry-run       Preview files without copying
  --gate          Run 'python gate/check.py' in each *Compute package before syncing
  --build         Run 'l3build unpack' in each *Compute package before syncing
  --release       Shorthand for --gate --build --sync-builtin
  --include-test  Include TeX-Style Packages/Test/* packages
  --sync-builtin  Update matching files in TeX Editor/builtin_packages/ from TeX Packages
  --library <dir> TeX-Style library to install (default: TeX-Style Library)
  --dest <dir>    Target directory (default: ~/.fasttex/packages)
  --verbose, -v   Print every copied file`);
      process.exit(0);
    }
  }
  return args;
}

function isTexPackageFile(name) {
  if (name.endsWith('.code.tex')) return true;
  return TEX_EXTS.has(path.extname(name).toLowerCase());
}

function listPackageFiles(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs
    .readdirSync(dir, { withFileTypes: true })
    .filter((d) => d.isFile() && isTexPackageFile(d.name))
    .map((d) => path.join(dir, d.name));
}

function collectComputePackages(buildFirst, runGate) {
  const baseDir = path.join(ROOT_DIR, 'TeX Packages', 'TeX-Compute Library');
  const entries = [];

  for (const pkg of COMPUTE_PACKAGES) {
    const pkgDir = path.join(baseDir, pkg);
    if (!fs.existsSync(pkgDir)) continue;

    if (runGate) {
      const gateScript = path.join(pkgDir, 'gate', 'check.py');
      if (fs.existsSync(gateScript)) {
        console.log(`[gate] Running gate/check.py in ${pkg}...`);
        execSync('python gate/check.py', { cwd: pkgDir, stdio: 'inherit' });
      }
    }

    if (buildFirst) {
      console.log(`[build] Running l3build unpack in ${pkg}...`);
      execSync('l3build unpack', { cwd: pkgDir, stdio: 'inherit' });
    }

    const unpackedDir = path.join(pkgDir, 'build', 'unpacked');
    const srcDir = path.join(pkgDir, 'src');
    const unpackedFiles = listPackageFiles(unpackedDir);
    const chosenDir = unpackedFiles.length > 0 ? unpackedDir : srcDir;
    const files = unpackedFiles.length > 0 ? unpackedFiles : listPackageFiles(srcDir);

    // drivers/ holds runtime files that src/ loads. With drivers/PARTS only the
    // assembled .sty files are runtime files; the .code.tex files are their sources.
    const driverDir = path.join(pkgDir, 'drivers');
    const assembled = fs.existsSync(path.join(driverDir, 'PARTS'));
    const seen = new Set(files.map((f) => path.basename(f)));
    for (const f of listPackageFiles(driverDir)) {
      if (assembled && !f.endsWith('.sty')) continue;
      if (!seen.has(path.basename(f))) files.push(f);
    }

    entries.push({
      name: pkg,
      group: 'tex-compute',
      sourceDir: path.relative(ROOT_DIR, chosenDir).replace(/\\/g, '/'),
      files,
    });
  }
  return entries;
}

// The TeX-Style group comes from Library/ only: core + styles/*, installed flat.
function collectStylePackages(buildFirst, includeTest, library, stageDir = null) {
  const entries = [];

  for (const project of listProjects(library).projects) {
    if (buildFirst && fs.existsSync(path.join(project.dir, 'build.lua'))) {
      console.log(`[build] Running l3build unpack in ${project.kind === 'core' ? 'core' : `styles/${project.name}`}...`);
      execSync('l3build unpack', { cwd: project.dir, stdio: 'inherit' });
    }
    let files = installFiles(project, library);
    if (buildFirst && stageDir) {
      fs.mkdirSync(stageDir, { recursive: true });
      files = files.map((f) => {
        const dst = path.join(stageDir, path.basename(f));
        fs.copyFileSync(f, dst);
        return dst;
      });
    }
    if (files.length > 0) {
      entries.push({
        name: project.kind === 'core' ? 'tsbook' : `tsstyle-${project.name}`,
        group: 'tex-style',
        sourceDir: path.relative(ROOT_DIR, path.join(project.dir, 'src')).replace(/\\/g, '/'),
        files,
      });
    }
  }

  if (includeTest) {
    const testDir = path.join(ROOT_DIR, 'TeX Packages', 'TeX-Style Packages', 'Test');
    if (fs.existsSync(testDir)) {
      for (const sub of fs.readdirSync(testDir, { withFileTypes: true })) {
        if (!sub.isDirectory()) continue;
        const subDir = path.join(testDir, sub.name);
        const files = listPackageFiles(subDir);
        if (files.length > 0) {
          entries.push({
            name: sub.name,
            group: 'tex-style-test',
            sourceDir: path.relative(ROOT_DIR, subDir).replace(/\\/g, '/'),
            files,
          });
        }
      }
    }
  }

  return entries;
}

// The kpathsea search of ~/.fasttex/packages is flat, so every installed name must be unique.
function findDuplicates(entries) {
  const owners = new Map();
  for (const entry of entries) {
    for (const file of entry.files) {
      const key = path.basename(file).toLowerCase();
      owners.set(key, [...(owners.get(key) ?? []), path.relative(ROOT_DIR, file).replace(/\\/g, '/')]);
    }
  }
  return [...owners].filter(([, files]) => files.length > 1);
}

// Files written by an earlier run, according to its manifest. Nothing else is ever deleted.
function previouslyInstalled(dest) {
  const manifestFile = path.join(dest, 'manifest.json');
  if (!fs.existsSync(manifestFile)) return [];
  try {
    const manifest = JSON.parse(fs.readFileSync(manifestFile, 'utf8'));
    return manifest.packages.flatMap((p) => p.files).filter((name) => name === path.basename(name));
  } catch {
    console.warn(`[warn] Unreadable ${manifestFile}; no old file is removed`);
    return [];
  }
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const stageDir = args.build ? fs.mkdtempSync(path.join(os.tmpdir(), 'ts-sync-')) : null;
  try {
    const computeEntries = collectComputePackages(args.build, args.gate);
    const styleEntries = collectStylePackages(args.build, args.includeTest, args.library, stageDir);
    const allEntries = [...computeEntries, ...styleEntries];

    const duplicates = findDuplicates(allEntries);
    if (duplicates.length > 0) {
      for (const [name, files] of duplicates) console.error(`[error] Duplicate file name "${name}": ${files.join(', ')}`);
      process.exit(1);
    }

    let totalFiles = 0;

    if (!args.dryRun) {
      fs.mkdirSync(args.dest, { recursive: true });
    }

    const installed = new Set(allEntries.flatMap((e) => e.files.map((f) => path.basename(f).toLowerCase())));
    for (const name of previouslyInstalled(args.dest)) {
      const stale = path.join(args.dest, name);
      if (installed.has(name.toLowerCase()) || !fs.existsSync(stale)) continue;
      console.log(`${args.dryRun ? '[dry-run]' : '[remove]'} ${stale} (no longer part of any package)`);
      if (!args.dryRun) fs.rmSync(stale);
    }

    const manifestPackages = [];

    for (const entry of allEntries) {
      const copiedNames = [];
      for (const srcFile of entry.files) {
        const fileName = path.basename(srcFile);
        copiedNames.push(fileName);
        totalFiles++;

        const destFile = path.join(args.dest, fileName);
        if (args.verbose || args.dryRun) {
          console.log(`${args.dryRun ? '[dry-run]' : '[copy]'} ${entry.sourceDir}/${fileName} -> ${destFile}`);
        }
        if (!args.dryRun) {
          fs.copyFileSync(srcFile, destFile);
        }

        const builtinMirror = path.join(ROOT_DIR, 'TeX Editor', 'builtin_packages', fileName);
        if (args.syncBuiltin && fs.existsSync(builtinMirror)) {
          console.log(`${args.dryRun ? '[dry-run]' : '[sync-builtin]'} ${entry.sourceDir}/${fileName} -> TeX Editor/builtin_packages/${fileName}`);
          if (!args.dryRun) {
            fs.copyFileSync(srcFile, builtinMirror);
          }
        }
      }

      manifestPackages.push({
        name: entry.name,
        group: entry.group,
        sourceDir: entry.sourceDir,
        files: copiedNames,
      });
    }

    const manifest = {
      generatedAt: new Date().toISOString(),
      workspaceRoot: ROOT_DIR,
      destDir: args.dest,
      packageCount: manifestPackages.length,
      fileCount: totalFiles,
      packages: manifestPackages,
    };

    if (!args.dryRun) {
      fs.writeFileSync(path.join(args.dest, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n', 'utf8');
    }

    if (args.build && !args.dryRun) {
      const required = ['tsbook.cls', 'tsstyle-plain.sty', 'tsstyle-cornell.sty', 'tccore.sty', 'fastfunc.sty'];
      const missing = required.filter((f) => !fs.existsSync(path.join(args.dest, f)));
      if (missing.length > 0) {
        console.error(`[error] Post-sync check failed! Missing core files in ${args.dest}: ${missing.join(', ')}`);
        process.exit(1);
      }
    }

    console.log(
      `\n${args.dryRun ? '[dry-run] Would sync' : '[done] Synced'} ${totalFiles} files from ${manifestPackages.length} packages into ${args.dest}`
    );
  } finally {
    if (stageDir) fs.rmSync(stageDir, { recursive: true, force: true });
  }
}

main();

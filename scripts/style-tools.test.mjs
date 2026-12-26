// Tests of the TeX-Style tools on a throwaway library. Needs TeX Live (latexmk, lualatex, Ghostscript).
// Run: node --test scripts/style-tools.test.mjs
import { after, test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { checkLibrary } from './check-style.mjs';
import { inspectLog, styleCi } from './style-ci.mjs';
import { changedPages, styleVisual } from './style-visual.mjs';
import { ROOT } from './style-lib.mjs';

const work = fs.mkdtempSync(path.join(os.tmpdir(), 'style-tools-'));
after(() => fs.rmSync(work, { recursive: true, force: true }));

const write = (base, files) => {
  for (const [name, content] of Object.entries(files)) {
    const file = path.join(base, name);
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, content);
  }
};
const docs = (dir) => ({
  [`${dir}/README.md`]: '#\n', [`${dir}/CHANGELOG.md`]: '#\n', [`${dir}/build.lua`]: 'module="x"\n',
  [`${dir}/.latexmkrc`]: '\n', [`${dir}/docs/api-reference.md`]: '#\n',
});

// A minimal library that follows the rules: a class that loads the requested style, and one style.
function library(name) {
  const dir = path.join(work, name);
  write(dir, {
    ...docs('core'),
    'core/src/tsbook.cls': [
      '\\NeedsTeXFormat{LaTeX2e}[2023-11-01]',
      '\\ProvidesExplClass{tsbook}{2026-12-19}{1.0.0}{Test class}',
      '\\str_new:N \\g_tsbook_style_str',
      '\\keys_define:nn { tsbook/cls } { style .code:n = { \\str_gset:Ne \\g_tsbook_style_str {#1} } }',
      '\\ProcessKeyOptions [ tsbook/cls ]',
      '\\LoadClass { article }',
      '\\clist_const:Nn \\c_tsbook_components_clist { note }',
      '\\exp_args:Ne \\RequirePackage { tsstyle- \\str_use:N \\g_tsbook_style_str }', '',
    ].join('\n'),
    'core/testfiles/tsbook-001.lvt': '\\TYPE{x}\n',
    'core/testfiles/tsbook-001.tlg': 'x\n',
    'core/examples/conformance.tex': '\\documentclass[style=\\ConformanceStyle]{tsbook}\n\\begin{document}\nA\n\\end{document}\n',
    ...docs('styles/demo'),
    'styles/demo/src/tsstyle-demo.sty': '\\ProvidesExplPackage{tsstyle-demo}{2026-12-19}{1.0.0}{Demo}\n',
    'styles/demo/examples/showcase.tex': '\\documentclass[style=demo]{tsbook}\n\\begin{document}\nOne\\newpage Two\n\\end{document}\n',
    'styles/later/design/master-spec.md': '#\n',
  });
  return dir;
}

test('check-style accepts a conforming library and skips planned styles', () => {
  const { errors, projects, planned } = checkLibrary(library('good'));
  assert.deepEqual(errors, []);
  assert.equal(projects.length, 2);
  assert.deepEqual(planned, ['later']);
});

test('check-style fails on an empty library', () => {
  assert.match(checkLibrary(path.join(work, 'nothing')).errors.join(), /0 projects/);
});

test('check-style reports each broken rule', () => {
  const dir = library('bad');
  write(dir, {
    'styles/demo/src/tsstyle-demo.sty': [
      '\\ProvidesExplPackage{tsstyle-demo}{2026-12-19}{1.0.0}{Demo}',
      '\\def\\x{}',
      '\\definecolor{tcPrimary}{HTML}{000000}',
      '\\RequirePackage{sub/part}',
      '\\RequirePackage{kvoptions}',
      '\\RequirePackage{tsstyle-other}',
      '\\keys_define:nn { demo } { badKey .tl_set:N = \\l_tmpa_tl }',
      '\\NewDocumentCommand \\BookThing { g } {}',
      '\\tsbook_implement:nn { nosuch } { }', '',
    ].join('\n'),
    'styles/demo/src/notes.txt': 'x\n',
    'core/testfiles/tsbook-001.tlg': '',
  });
  fs.rmSync(path.join(dir, 'styles/demo/README.md'));
  const text = checkLibrary(dir).errors.join('\n');
  for (const rule of ['STR-1', 'SRC-6', 'LNG-5', 'TOK-1', 'SRC-3', 'LNG-3', 'SRC-2', 'LNG-7', 'API-1', 'QA-2']) {
    assert.match(text, new RegExp(`^${rule} `, 'm'), rule);
  }
  assert.match(text, /argument type g/);
  assert.match(text, /unknown component "nosuch"/);
});

test('check-style allows raw LaTeX with a reason and colours in a token block', () => {
  const dir = library('allowed');
  write(dir, {
    'styles/demo/src/tsstyle-demo.sty': [
      '\\ProvidesExplPackage{tsstyle-demo}{2026-12-19}{1.0.0}{Demo}',
      '% <tokens>', '\\definecolor{tcPrimary}{HTML}{000000}', '% </tokens>',
      '% TikZ styles need catcodes of the document',
      '\\ExplSyntaxOff', '\\def\\x{}', '\\ExplSyntaxOn', '',
    ].join('\n'),
  });
  assert.deepEqual(checkLibrary(dir).errors, []);
});

test('sync installs flat, refuses duplicate names and removes only its own old files', () => {
  const dir = library('sync');
  const dest = path.join(work, 'installed');
  write(dir, { 'styles/demo/src/assets/demo-mark.pdf': 'x' });
  const sync = () => spawnSync(process.execPath,
    [path.join(ROOT, 'scripts', 'sync-packages.mjs'), '--library', dir, '--dest', dest], { encoding: 'utf8' });
  assert.equal(sync().status, 0);
  for (const name of ['tsbook.cls', 'tsstyle-demo.sty', 'demo-mark.pdf']) assert.ok(fs.existsSync(path.join(dest, name)), name);
  write(dest, { 'mine.sty': 'x' });
  fs.rmSync(path.join(dir, 'styles/demo/src/assets'), { recursive: true });
  assert.equal(sync().status, 0);
  assert.ok(!fs.existsSync(path.join(dest, 'demo-mark.pdf')));
  assert.ok(fs.existsSync(path.join(dest, 'mine.sty')));
  write(dir, { 'styles/demo/src/tsbook.cls': 'x' });
  const result = sync();
  assert.equal(result.status, 1);
  assert.match(result.stderr, /Duplicate file name "tsbook.cls"/);
});

test('log inspection catches what latexmk lets through', () => {
  const { problems, overfull } = inspectLog('Missing character: There is no x\nOverfull \\hbox (3.0pt too wide)\nOverfull \\hbox (0.4pt too wide)\n');
  assert.equal(problems.length, 1);
  assert.equal(overfull, 1);
});

test('changed pages include added and removed ones', () => {
  assert.deepEqual(changedPages(['a', 'b'], ['a', 'c', 'd']), [2, 3]);
  assert.deepEqual(changedPages(['a', 'b'], ['a']), [2]);
});

test('style-ci builds from the clean install; visual baseline detects a change', async () => {
  const dir = library('build');
  const out = path.join(work, 'out');
  const first = await styleCi({ library: dir, out });
  assert.deepEqual(first.results.map((r) => [r.document, r.problems]), [['conformance', []], ['showcase', []]]);

  assert.equal(styleVisual('check', { library: dir, out })[0].status, 'skip');
  assert.equal(styleVisual('approve', { library: dir, out })[0].status, 'pass');
  await styleCi({ library: dir, out });
  assert.equal(styleVisual('check', { library: dir, out })[0].message, '2 page(s) unchanged');

  const showcase = path.join(dir, 'styles/demo/examples/showcase.tex');
  fs.writeFileSync(showcase, fs.readFileSync(showcase, 'utf8').replace('Two', 'Three'));
  await styleCi({ library: dir, out });
  assert.equal(styleVisual('check', { library: dir, out })[0].message, 'page(s) changed: 2');

  write(dir, { 'styles/demo/src/tsstyle-demo.sty': '\\ProvidesExplPackage{tsstyle-demo}{2026-12-19}{1.0.0}{Demo}\n\\RequirePackage{tsstyle-demo-missing}\n' });
  const broken = await styleCi({ library: dir, out, only: ['demo'] });
  assert.ok(broken.results.every((r) => r.problems.length > 0));
});

// The editor ships copies of the runtime lua engines and tsbook-schema.json; they must not drift.
test('editor builtin_packages mirrors the library', () => {
  const builtin = path.join(ROOT, 'TeX Editor', 'builtin_packages');
  const lib = path.join(ROOT, 'TeX Packages', 'TeX-Style Packages', 'Library');
  const luaDir = path.join(lib, 'core', 'src', 'lua');
  const sources = [
    ...fs.readdirSync(luaDir).filter((n) => n.endsWith('.lua')).map((n) => path.join(luaDir, n)),
    path.join(lib, 'tsbook-schema.json'),
  ];
  const text = (file) => fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
  for (const source of sources) {
    const copy = path.join(builtin, path.basename(source));
    assert.ok(fs.existsSync(copy), `missing ${path.basename(source)} in builtin_packages`);
    assert.equal(text(copy), text(source), `${path.basename(source)} differs from the library`);
  }
});

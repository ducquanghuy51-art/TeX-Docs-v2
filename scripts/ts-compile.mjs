#!/usr/bin/env node
/**
 * Biên dịch tài liệu TeX-Docs (tsbook + TeX-Compute) bằng 1 lệnh duy nhất.
 * Tự động kiểm tra ~/.fasttex/packages, gắn TEXINPUTS/LUAINPUTS và chạy lualatex 2 lượt.
 *
 * Cách dùng:
 *   node scripts/ts-compile.mjs path/to/main.tex [--runs 2] [--dest ~/.fasttex/packages]
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

function parseArgs(argv) {
  const out = { file: '', runs: 2, dest: path.join(os.homedir(), '.fasttex', 'packages') };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === '--runs' && argv[i + 1]) out.runs = Number(argv[++i]);
    else if (a === '--dest' && argv[i + 1]) out.dest = path.resolve(argv[++i]);
    else if (a === '--help' || a === '-h') {
      console.log('Usage: node scripts/ts-compile.mjs <file.tex> [--runs 2] [--dest <packages-dir>]');
      process.exit(0);
    } else if (!out.file) out.file = path.resolve(a);
  }
  return out;
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.file || !fs.existsSync(args.file)) {
    console.error(`[error] Không tìm thấy tệp .tex: ${args.file || '(chưa truyền)'}`);
    process.exit(1);
  }
  const required = ['tsbook.cls', 'tsstate.lua'];
  const missing = required.filter((f) => !fs.existsSync(path.join(args.dest, f)));
  if (missing.length > 0) {
    console.error(
      `[error] Thiếu ${missing.join(', ')} trong ${args.dest}.\n` +
      `Hãy chạy trước: node scripts/sync-packages.mjs --build`
    );
    process.exit(1);
  }

  const cwd = path.dirname(args.file);
  const base = path.basename(args.file);
  const sep = path.delimiter;
  const search = ['.', args.dest, ''].join(sep);
  const env = {
    ...process.env,
    TEXINPUTS: process.env.TEXINPUTS ? `${search}${process.env.TEXINPUTS}` : search,
    LUAINPUTS: process.env.LUAINPUTS ? `${search}${process.env.LUAINPUTS}` : search,
  };

  for (let pass = 1; pass <= args.runs; pass += 1) {
    console.log(`[lualatex] Lượt ${pass}/${args.runs}: ${base}`);
    execFileSync('lualatex', ['-interaction=nonstopmode', '-halt-on-error', base], {
      cwd,
      env,
      stdio: 'inherit',
    });
  }

  const pdfPath = args.file.replace(/\.tex$/i, '.pdf');
  if (fs.existsSync(pdfPath)) {
    console.log(`[done] Đã tạo PDF: ${pdfPath}`);
  } else {
    console.error(`[error] Không thấy tệp PDF sau khi biên dịch: ${pdfPath}`);
    process.exit(1);
  }
}

main();

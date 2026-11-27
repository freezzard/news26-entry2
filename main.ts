// The World in One Day — Thursday 26 November 2026, make.fun entry 2.
// The digest image is drawn by paint.py (Pillow, all code, no network) and
// shipped as entry.png beside this file. This program only validates that
// image against the competition gate and copies it to /output/entry.png.
// Node 22, standard library only; deterministic: the same bytes every run.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function buildCrcTable(): number[] {
  const table: number[] = [];
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) {
      const shifted = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      c = shifted;
    }
    table.push(c >>> 0);
  }
  return table;
}

const CRC_TABLE = buildCrcTable();

function fail(message: string): never {
  throw new Error(`entry.png rejected: ${message}`);
}

function readU32(buf: Buffer, offset: number): number {
  const value = buf.readUInt32BE(offset);
  return value;
}

function chunkCrc(buf: Buffer, start: number, length: number): number {
  const type = buf.subarray(start + 4, start + 8);
  const data = buf.subarray(start + 8, start + 8 + length);
  const whole = Buffer.concat([type, data]);
  let crc = 0xffffffff;
  for (let i = 0; i < whole.length; i++) {
    const idx = (crc ^ whole[i]) & 0xff;
    crc = (crc >>> 8) ^ CRC_TABLE[idx];
  }
  const computed = (crc ^ 0xffffffff) >>> 0;
  return computed;
}

function walkChunks(buf: Buffer): { seenIdat: boolean; lastType: string; end: number } {
  let offset = 8;
  let seenIdat = false;
  let idatBytes = 0;
  let lastType = '';
  while (offset + 12 <= buf.length) {
    const length = readU32(buf, offset);
    const type = buf.toString('ascii', offset + 4, offset + 8);
    const chunkEnd = offset + 12 + length;
    const fits = chunkEnd <= buf.length;
    if (fits === false) {
      fail(`chunk ${type} overruns the file`);
    }
    const stored = readU32(buf, offset + 8 + length);
    const crcOk = chunkCrc(buf, offset, length) === stored;
    if (crcOk === false) {
      fail(`chunk ${type} has a bad CRC`);
    }
    if (type === 'IDAT') {
      seenIdat = true;
      idatBytes += length;
    }
    lastType = type;
    offset = chunkEnd;
    if (type === 'IEND') {
      break;
    }
  }
  if (seenIdat === false) {
    fail('no IDAT chunk found');
  }
  if (idatBytes === 0) {
    fail('IDAT chunks carry no image data');
  }
  const result = { seenIdat, lastType, end: offset };
  return result;
}

function validatePng(buf: Buffer): { width: number; height: number } {
  const sizeOk = buf.length <= MAX_BYTES;
  if (sizeOk === false) {
    fail(`size ${buf.length} exceeds ${MAX_BYTES}`);
  }
  const signatureOk = buf.subarray(0, 8).equals(PNG_SIGNATURE);
  if (signatureOk === false) {
    fail('bad PNG signature');
  }
  const ihdrLength = readU32(buf, 8);
  const ihdrType = buf.toString('ascii', 12, 16);
  const ihdrShapeOk = ihdrLength === 13 && ihdrType === 'IHDR';
  if (ihdrShapeOk === false) {
    fail('first chunk is not a 13-byte IHDR');
  }
  const width = readU32(buf, 16);
  const height = readU32(buf, 20);
  const sizeMatch = width === EXPECTED_WIDTH && height === EXPECTED_HEIGHT;
  if (sizeMatch === false) {
    fail(`dimensions ${width}x${height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`);
  }
  const bitDepth = buf[24];
  const colorType = buf[25];
  const depthOk = bitDepth === 8 && (colorType === 2 || colorType === 6);
  if (depthOk === false) {
    fail(`bit depth ${bitDepth} / color type ${colorType}, expected 8-bit RGB(A)`);
  }
  const interlace = buf[28];
  const interlaceOk = interlace === 0;
  if (interlaceOk === false) {
    fail(`interlaced PNG (method ${interlace}), expected non-interlaced`);
  }
  const walked = walkChunks(buf);
  const tailOk = walked.end === buf.length && walked.lastType === 'IEND';
  if (tailOk === false) {
    fail('file does not end with IEND at the last byte');
  }
  return { width, height };
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, 'entry.png');
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
  mkdirSync(outDir, { recursive: true });
  const bytes = readFileSync(source);
  const dims = validatePng(bytes);
  const digest = createHash('sha256').update(bytes).digest('hex');
  copyFileSync(source, join(outDir, 'entry.png'));
  console.log(`entry.png OK: ${dims.width}x${dims.height}, ${bytes.length} bytes, sha256 ${digest}`);
}

main();

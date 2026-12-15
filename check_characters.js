const assert = require('node:assert/strict');
const fs = require('node:fs');

for (const name of ['amaw', 'hael']) {
  const bytes = fs.readFileSync(`${__dirname}/${name}.bin`);
  const groups = JSON.parse(fs.readFileSync(`${__dirname}/${name}.json`, 'utf8'));
  assert.equal(bytes.length % 36, 0);
  assert.deepEqual(Object.keys(groups), ['body', 'leftLeg', 'rightLeg', 'leftArm', 'rightArm']);
  let cursor = 0;
  for (const part of Object.values(groups)) {
    assert.equal(part.start, cursor);
    assert.ok(part.count > 0 && part.count % 3 === 0);
    assert.equal(part.pivot.length, 3);
    cursor += part.count;
  }
  assert.equal(cursor, bytes.length / 36);
  for (let offset = 0; offset < bytes.length; offset += 4)
    assert.ok(Number.isFinite(bytes.readFloatLE(offset)), `${name}: invalid float at ${offset}`);
  console.log(`${name}: ${cursor} vertices, ${bytes.length} bytes OK`);
}

for (const name of ['amaw', 'hael']) {
  const path = `${__dirname}/characters_v2/${name}`;
  if (!fs.existsSync(path + '.json')) continue;
  const m = JSON.parse(fs.readFileSync(path + '.json', 'utf8'));
  const v = fs.readFileSync(path + '.vertices');
  const idx = fs.readFileSync(path + '.indices');
  assert.equal(m.stride, 64);
  assert.equal(v.length, m.vertices * 64);
  assert.equal(idx.length, m.indices * 4);
  assert.equal(m.indices % 3, 0);
  assert.equal(m.pivots.length, 4);
  assert.ok(m.pivots.every(p => p.length === 3 && p.every(Number.isFinite)));
  for (let off = 0; off < v.length; off += 64) {
    for (let j = 0; j < 64; j += 4) assert.ok(Number.isFinite(v.readFloatLE(off + j)));
    const weights = [48, 52, 56, 60].map(j => v.readFloatLE(off + j));
    assert.ok(weights.every(w => w >= 0 && w <= 1.00001));
    assert.ok(weights.reduce((a,b) => a+b, 0) <= 1.00001);
  }
  for (let off = 0; off < idx.length; off += 4) assert.ok(idx.readUInt32LE(off) < m.vertices);
  assert.ok(fs.statSync(path + '.png').size > 0);
  console.log(`${name} V2: ${m.vertices} vertices, ${m.indices / 3} faces, buffers OK`);
}

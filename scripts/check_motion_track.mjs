// Node 24 reads these dependency-free TypeScript helpers directly.
import assert from 'node:assert/strict';
import {sampleMotionTrack} from '../skills/threejs-aaa-vfx-builder/assets/vfx-kit/MotionTrack.ts';

const out = {phase:0, first:0, second:0, blend:0};
const examples = [
  [-2, 1, 4, 'once', 0, 0, 1, 0],
  [0.5, 1, 4, 'once', 0.5, 1, 2, 0.5],
  [2, 1, 4, 'once', 1, 3, 3, 0],
  [0.875, 1, 4, 'loop', 0.875, 3, 0, 0.5],
  [0.875, 1, 5, 'loop-with-end', 0.875, 3, 4, 0.5],
  [1, 1, 4, 'loop', 0, 0, 1, 0],
  [-1, 1, 5, 'loop-with-end', 0, 0, 1, 0],
  [-0.25, 2, 4, 'loop', 0.875, 3, 0, 0.5],
  [1, 2, 1, 'once', 0.5, 0, 0, 0],
  [2.5, 1, 1, 'loop', 0.5, 0, 0, 0],
  [0.875, 1, 8, 'loop', 0.875, 7, 0, 0],
  [0.875, 1, 4, 'loop', 0.875, 3, 0, 0.5],
];
for (const [t, d, n, mode, phase, first, second, blend] of examples) {
  assert.equal(sampleMotionTrack(t,d,n,mode,out), out);
  assert.deepEqual(out, {phase,first,second,blend});
}
const invalid = [
  [NaN,1,2,'once'], [0,Infinity,2,'once'], [0,0,2,'once'],
  [0,1,0,'once'], [0,1,2.5,'loop'], [0,1,1,'loop-with-end'], [0,1,2,'other'],
];
for (const args of invalid) assert.throws(()=>sampleMotionTrack(...args,out),RangeError);
let count = 0;
for (const n of [2,3,24,61]) {
  for (let tick = -600; tick <= 600; ++tick) {
    const t = tick / 120;
    const a = {...sampleMotionTrack(t, 0.85, n, 'loop', out)};
    const b = sampleMotionTrack(t, 0.85, n + 1, 'loop-with-end', out);
    assert.ok(a.phase >= 0 && a.phase < 1 && a.blend >= 0 && a.blend < 1);
    assert.ok(a.first >= 0 && a.first < n && a.second >= 0 && a.second < n);
    assert.deepEqual(a, {...b,second:b.second % n});
    count++;
  }
}
console.log(examples.length+' pose cases, '+invalid.length+' invalid inputs and '+count+' loop comparisons passed');

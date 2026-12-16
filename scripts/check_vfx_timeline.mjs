// Run with Node 24. This checks returned entries, not actual audio delivery.
import assert from "node:assert/strict";
import {collectCrossedCues} from "../skills/threejs-aaa-vfx-builder/assets/vfx-kit/VfxTimeline.ts";

const cue = { id: "tick", at: 0.2 };
const samples = [
  ["zero excluded", [{id: "start", at: 0}], 0, 0.1, []],
  ["right closed", [cue], 0.1, 0.2, ["tick"]],
  ["left open", [cue], 0.2, 0.3, []],
  ["forward", [cue], 0.1, 0.3, ["tick"]],
  ["paused", [cue], 0.2, 0.2, []],
  ["reverse", [cue], 0.3, 0.1, []],
  ["recross", [cue], 0.1, 0.3, ["tick"]],
  ["exact limit", [cue], 0, 0.25, ["tick"]],
  ["long jump", [cue], 0.1, 0.4, []],
  ["override", [cue], 0.1, 0.4, ["tick"], 0.5],
  ["duplicates", [cue, cue], 0.1, 0.3, ["tick", "tick"]],
  ["input order", [cue, {id: "early", at: 0.15}], 0.1, 0.3, ["tick", "early"]],
];
for (const [label, cues, prev, now, expected, maxStep] of samples) {
  const ids = collectCrossedCues(cues, prev, now, maxStep).map(c => c.id);
  assert.deepEqual(ids, expected, label);
}
console.log(samples.length + " timeline helper cases passed");

# One clock across representations

## Pick the invariant before the renderer

Ask what a player would get wrong after the switch. For a tether, the endpoints and the direction of travel are often indispensable. For a looping emblem, the silhouette at the turn may be enough. Inspect reference frames relative to a stable feature. A rendered clip can show a timing relationship without identifying its simulation.

Try a discriminating input. Move the target halfway through, rotate the camera, interrupt just before contact or vary the starting phase. Reject a cheaper version if the leading edge detaches, the warning reverses, or the impact survives cancellation. A fixed camera and no dynamic target can make a plain atlas adequate.

| Relation | Generate once | Store | Update live |
| --- | --- | --- | --- |
| Bolt twisting between two moving points | Local noise and width profile | Sampled curve or noise tile | Read both endpoints after transforms, rebuild the spine and taper noise to zero at its ends |
| A rigid shell cracks into a fixed pattern | Author or simulate trajectories | Per-piece transforms or a vertex animation texture with stable vertex lookup | Sample the local pose, transform once to the parent, and account for displaced bounds. Keep colliding pieces independent |
| Swirling mist around that shell | Render an isolated loop | Padded atlas cells with explicit ordering and alpha convention | Face the camera, align the clock and fade on cancellation. Suppress secondary cells before losing the main cue |

## Sample the same local time

[MotionTrack.ts](../assets/vfx-kit/MotionTrack.ts) takes seconds since the clip origin in its selected clock domain. Store the clip origin and any rate changes outside the sampler. Pause freezes that domain. Scrubbing selects an absolute time. A quality change reads that same time even if the two exports store different frame counts.

```ts
import { sampleMotionTrack } from './vfx-kit/MotionTrack';
const pose = { phase: 0, first: 0, second: 0, blend: 0 };
// Update with local time supplied by the existing timeline.
sampleMotionTrack(0.875, 1, 4, 'loop', pose);
// phase 0.875, frame 3 to frame 0, blend 0.5
```

- A one-shot stores both end poses. Use 'once' for clamped lookup and let the owning state decide when to hide the mesh. An atlas that holds each frame for an equal duration including the last instead uses min(N−1, floor(clamp01(t / duration) × N)). A negative local time alone does not tell you whether the effect is active.
- Four unique poses around a cycle use 'loop'. Five entries with the first pose repeated at the end use 'loop-with-end'. At 0.875 seconds in a one-second cycle the latter blends 3 to 4. Never hold the repeated pose for another interval. Single static frames use 'once' or 'loop'. Irregular keys need their authored timestamps.
- Interpolate only compatible data. Blend corresponding positions in the same space. Use quaternion interpolation for rotations. For cut silhouettes hold the selected cell to avoid double edges. Atlas filtering must not bleed across cells. For a deliberate freeze at a discontinuity store explicit intervals.
- Track lookup never emits a hit. The owning timeline can use [VfxTimeline.ts](../assets/vfx-kit/VfxTimeline.ts) for eligible forward cue crossings, with a separate occurrence policy. A seek or tier swap samples a pose without firing an impact. A history-dependent trail needs a bounded rebuild from the same seed and past anchors, a checkpoint, or an explicit reset. A pose alone cannot restore missing history.

## Reproduce the failure

Keep camera, inputs, seed, beat times and active count fixed. Save the same pre-contact, contact and cancel views for both paths. Compare bounds and endpoints in screen space, silhouette, direction, the first wrong frame and the cue log. Check repeated seeks, pauses, negative offsets, the last-to-first seam and mid-beat swaps. Profile initial load, resident textures, frame time and overdraw on the target. Numeric samples only establish index and interpolation behavior. Label screenshots, device timings and player recognition separately.

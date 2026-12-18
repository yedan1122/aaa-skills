/** A pose lookup only. The caller owns the clock, visibility and event delivery. */
export type MotionMode = 'once' | 'loop' | 'loop-with-end';

export interface MotionSample {
  /** Normalized clip time, 0..1 for once, [0, 1) for either loop. */
  phase: number;
  first: number;
  second: number;
  blend: number;
}

/**
 * Look up a uniform track in O(1) using local seconds, including negative seeks.
 * 'once' includes both end poses. 'loop' stores only unique poses.
 * 'loop-with-end' stores an extra copy of pose zero at the end for interpolation.
 * Reuse the output object. No history, event callbacks or allocations on valid input.
 */
export function sampleMotionTrack(
  localSeconds: number,
  durationSeconds: number,
  frameCount: number,
  mode: MotionMode,
  out: MotionSample,
): MotionSample {
  if (!Number.isFinite(localSeconds) || !Number.isFinite(durationSeconds) || durationSeconds <= 0 ||
      !Number.isSafeInteger(frameCount) || frameCount < 1 ||
      (mode !== 'once' && mode !== 'loop' && mode !== 'loop-with-end') ||
      (mode === 'loop-with-end' && frameCount < 2)) {
    throw new RangeError('Invalid motion track time, duration, frame count or loop convention');
  }
  const once = mode === 'once';
  const t = once ? localSeconds : localSeconds % durationSeconds;
  let phase = t === 0 ? 0 : t / durationSeconds;
  if (once) phase = Math.min(1, Math.max(0, phase));
  else {
    if (phase < 0) phase += 1;
    if (phase >= 1 || phase === 0) phase = 0;
  }
  const last = frameCount - 1;
  const position = frameCount === 1 ? 0 : phase * (mode === 'loop' ? frameCount : last);
  const first = Math.min(last, Math.floor(position));
  out.phase = phase;
  out.first = first;
  out.second = first < last ? first + 1 : mode === 'loop' ? 0 : last;
  out.blend = position - first;
  return out;
}

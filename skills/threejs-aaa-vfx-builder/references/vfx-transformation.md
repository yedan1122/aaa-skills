# Form changes in real time

## Decide what the player should infer

Choose the unit the camera can resolve. It can be a component, a seam, a gap or the moving boundary of a dense group. Track both the membership of the group and the constraints between members. Replacing a mesh can leave the same identity intact. Keeping every instance can still dissolve an old identity or establish a new one.

When reading a clip, locate where the old relationship last holds and the new one first reads. An overlap, disappearance or flash does not identify the implementation. Test two plausible readings by delaying or redirecting a single contribution in a reversible study.

| Intended event | What changes if a contribution is late? | Useful implementation choice |
| --- | --- | --- |
| Elements form a target | A region, support or shared response is delayed, or neighbors redistribute | Assign regions or roles in target space and tie local build-up to arrival. Allow many-to-one and one-to-many mappings. |
| An attached or contained element becomes free | Its departure, exposed gap or crossing of an opening changes | Sample its pose on the source at release. Preserve the opening, depth and initial direction where relevant. |
| A change triggers or powers an existing form | Activation changes while the structure can stay intact | Drive the response from the event, preserving the object's underlying pose. |
| A moving layer reveals a form | Visibility changes while the hidden motion can continue | Animate coverage or depth separately from the target's motion. |

Treat this as a test of an interpretation. If multiple outcomes fit, keep the ambiguity or try a different intervention. A delayed decorative input should not move a gameplay deadline. Do not infer collision, pickups or rewards from visual fragments.

## Model the transfer

Work forward from the old constraint and backward from the first convincing behavior of the result. A common pivot, silhouette edge or correlated movement can bridge the two. A brief crossing of trajectories alone cannot show that a group has locked together. Change a support or driver to vary the motion. For voluntary separation, the part might steer before release. For forced separation, hold one end back until the bind fails.

- Pick geometry after deciding the relationship. A moving cut or coverage mask, authored pieces, a deforming surface and instanced cohorts serve different purposes. No obligatory particle phase, global blast, fixed beat count, per-particle pairing or reversed playback.
- Sample world transforms after their animation update. At the actual release time capture the attached point in world space. For skinned or deformed sources sample the posed point or a matching animated anchor. An object's origin can be stationary while a point on its rim is moving.
- For inherited motion use the change of that same world point over a known time interval within the attached phase, or an analytical derivative. Include parent translation, angular contribution and local motion exactly once. Handle zero time, seeking and teleports explicitly. Add a deliberate impulse separately. Keep source history or a baked sample if the source cannot be evaluated at an earlier time.
- Keep targets attached to their intended frame. For an instance, express the desired world transform relative to the current instanced mesh. Use the inverse of the mesh world matrix times the desired world matrix, in that order, with a valid invertible transform. Avoid negative instance scale. Mark changed instance data for upload and keep culling bounds valid. Do not reapply parent motion after release.
- Where coverage transfers locally, drive retirement of the old surface and construction of the new one from the same local state. Inspect depth and silhouette for holes or double images. An old shell may remain for a release or reveal. Global opacity crossfades alone seldom tell the viewer which region went where.

## Verify without changing the rules

Record a stable event identity, seed, effect time and the source and target samples needed to replay. Separate sampled visual state from irreversible cues. For scrubbing, rebuild from the same inputs or replay a checkpoint. Releasing at the current parent pose after a seek will move the launch point. Preserve the live state on cancellation where appropriate, prevent false completion, and clear stale bindings, trails and pending cues before reuse.

Run at normal speed and at the target camera first. Then compare before, during and after a handoff, including a moving parent, direct seek, interrupted assembly, repeated activation and reduced detail. Check the source correspondence, final shared response and visibility of gameplay cues separately. If the source is illegible, keep a larger coherent region when reducing fine debris. A numerical check can verify motion continuity, not how the viewer reads the event.

中文复核时先看同一输入晚到会改变结构、动作还是可见范围。再看最容易断开的局部。若来源读不出来，先修交接处的边缘、空隙或动势。若来源清楚但事件读错，改输入与目标之间的依赖。

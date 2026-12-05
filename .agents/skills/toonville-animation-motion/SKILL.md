---
name: toonville-animation-motion
description: Mandatory chronological storyboard review, fluid character acting, physical movement, camera continuity, seamless 30-second installment handoffs, and animation quality control. Use with Toonville continuity, surgical edit, scene cohesion and audio continuity.
---

# Toonville animation and motion continuity

User directive, 2026-12-01: return to the beginning of the opening storyboard and work forward in order before animation. All keyframes must be cohesive. Consecutive 30-second videos must match when assembled. Movement must be fluid, not stiff or robotic.

This skill is a production gate, not authorization to render, alter canon, or redesign an approved asset. Read the current README.md, STORY.md, WORKFLOW.md and all applicable Toonville skills. Preserve the exact current master style and job blocks. Do not change existing technical delivery specifications in this skill; resolve any conflicting specifications explicitly before rendering or conforming.

## 1. Chronological storyboard review

- Start at the first beat of the actual opening, not the earlier Orion test. Review one shot at a time in story order. Verify the actual approved plate, finished keyframes, isolated layers, character and prop references, source hashes and known exceptions; missing files are NOT VERIFIED, never reconstructed by assumption.
- Review the previous shot, the current shot and the following shot together for action, screen direction, eyeline, camera geography, clothing, props, damage, weather, time, lighting, reactive state, emotion and pose continuity. The scene-cohesion skill applies to every figure. Do not retroactively modify an approved frame without specific authorization; identify defects and request the smallest necessary correction.
- Track DRAFT / NEEDS CORRECTION / APPROVED / NOT VERIFIED separately for plates, stills, prompts, rendered motion, final clip and audio. An approved still is not approved motion.
- Record each shot's story beat, shot ID, camera ID, start/end and intermediate anchor files, action intent, physical contact points, light ledger, dialogue timing, duration, transition, references, uncertainties, review findings and approval. Reuse assets first. Do not skip ahead until the shot's readiness is resolved, or the user explicitly defers it.
- Prepare motion prompts and timing during this review, but do not generate animation until the user authorizes the animation phase and each individual render.

## 2. Plan movement before writing the prompt

For every moving subject, specify the starting physical state and intended end state, not just a pose list. Use only the mechanics relevant to the shot; do not add gestures, camera moves, powers or actions merely to make motion more elaborate.

- Weight and balance: establish centre of mass, supporting limb, foot placement and pressure, direction of weight transfer, joint flexion and believable recovery. Maintain planted contacts relative to the ground and matching perspective; no skating, floating or penetration.
- Timing and spacing: motivated anticipation, acceleration, controlled deceleration, follow-through and settling where the action calls for them. Use arcs, varied timing and natural changes of speed; no mechanical constant-speed limbs, rigid whole-body movement or arbitrary pose snapping. Do not force a settle or pause at the end of an action that continues into the next shot.
- Coordination: hips, torso, shoulders, arms and head lead and follow in believable order. Natural counterbalance, elbow/knee articulation and hand/finger motion. Clothing, hair and accessories have restrained secondary motion with a slight lag, without changing their approved shapes or costume state. Respect gravity and inertia except where established powers or technology justify different movement.
- Acting: motivated gaze, subtle breathing, expression changes and purposeful gestures; stillness and held cel poses are allowed when intentional, with no forced idle twitching. Maintain the character's personality and emotional trajectory. Masked speech uses appropriate eyes, head and body acting without inventing a mouth opening.
- Walking/running: actual ground-contact cycle, heel/toe or other appropriate athletic contact, weight over support, alternating arm/leg coordination, clear travel direction and speed. No treadmill effect or repeated neutral reset.
- Combat: continuous attack and response, precise anatomical side, controlled trajectory, clear contact, recoil, momentum transfer, believable recovery and simultaneous reactions. Preserve the approved choreography and weapon state; no turn-based pauses, extra blows, teleports or unsolicited powers. Use approved speed lines, impact frames and slow motion only where planned; readable action takes priority over arbitrary smoothness.
- Props and environments: hands truly grip objects, fingers occlude correctly, objects maintain shape, scale and state; collisions have physical consequences at the established contact point. Preserve persistent damage and established positions. Do not generate arbitrary background movement.
- Camera: state one purposeful camera move, lens/framing, screen direction, start/end framing, velocity and any planned cut. Follow the established line of action, parallax and scene geography. No unexplained zoom, camera drift, spinning or morphing between plates. A deliberate cut, held frame or smear is not a defect if approved and stylistically coherent.

## 3. Motion prompt contract

Use one shot per prompt, as required by README. Put precise motion direction in the subject section before the full exact character descriptions and complete current README video/job block. Fill only authorized slots; retain the master style line verbatim. Do not create a competing style block or shorten one without the user's permitted exception. For isolated character animation follow the current plate-lock workflow and authorized key background; do not submit a locked plate for generative reconstruction. Do not pretend a tool supports reference slots, exact endpoint locking, audio-off controls or frame rate if unverified.

Subject planning template (not a complete prompt):
- Shot ID and story moment; exact start/end references and camera.
- Starting pose, support, momentum, gaze, prop and action state.
- Ordered timed action beats, with body mechanics and contact points; timing must fit the shot duration. Distinguish normal speed from approved slow motion.
- Secondary motion, expression, environmental light and depth change caused by actual movement.
- Camera trajectory and continuity constraints; no unsolicited cuts, effects or text.
- Ending pose, foot/contact state, travel velocity, gaze and camera momentum; whether motion carries through or settles.
- Dialogue timing/mouth visibility if applicable; sound generation off under the audio-continuity skill.

Positive shot-specific directions are required; generic "fluid motion" and a negative prompt alone are insufficient. Check the timed action against the start/end anchors and neighboring shots. Show the full copyable prompt, references, duration, current tool settings and cost if available; disclose unavailable data. Wait for fresh explicit go-ahead. A changed prompt, edit or retry requires another go-ahead.

## 4. Thirty-second installment continuity

- Build a continuous master timeline from approved shot durations. Each delivered installment is exactly 30 seconds at the resolved current delivery specification. Do not cram, speed up or omit story beats to fit the boundary. Individual shot render lengths may differ from final edit lengths; record the planned trim, handles and any approved retiming.
- Prefer natural cuts at 30-second boundaries where possible. For continuous motion across a boundary, preserve the exact accepted outgoing state as the incoming reference when supported. Match position, scale, body pose, supporting foot, gait phase, velocity vector, direction, gaze, expression, hands, prop orientation, power/damage state, light, camera transform and camera velocity. The next clip continues the movement, not a new neutral pose.
- A shared anchor is a reference to the same moment, not a duplicate held frame in the finished edit. Remove overlap or duplicate frames only in the working assembly; preserve original renders. Do not hard-insert a matching still if it causes a jump, freeze or momentum reset. For a deliberate cut, use the separately approved next camera and match action, eyeline and geography rather than morphing backgrounds.
- The outgoing **actual rendered and accepted** endpoint is checked against the planned anchor before approving the next input. If it drifts, stop and resolve the mismatch with the smallest separately authorized repair or bridge. Never treat a planned still as proof that the actual render ends there.
- Inspect the tail of each clip and the head of the next together at normal speed, slow playback and frame-by-frame around the join. Check pose phase, lighting, speed, camera, prop and audio carryover. A join fails if there is a pop, duplicate pause, dropped action, lighting jump, reversed direction or obvious reset. Preserve intentional editorial cuts.
- Maintain a boundary record: outgoing and incoming IDs/files/hashes, actual endpoint frame index and time, start/end pose and movement, camera state, environment/effects/prop state, transition type, trim/overlap, audio carryover and separate approval. Keep all boundaries on a single master timeline, with exact frame counts once specifications are resolved.

## 5. Render, conform and inspect

- Preserve source renders as immutable. Review source motion before interpolating, conforming or splicing. Use the existing authorized compositing workflow for character-only motion, matching camera motion through deterministic transforms of separate working copies where required. A moving camera needs an approved camera path or appropriate approved views; do not invent unseen geometry.
- For lossless plate-locked frames, compare against the corresponding authorized plate or documented camera transform outside actual masks. A compressed video is not pixel-identical proof; label visual checks and pixel checks separately. Never claim all-frame audit if only samples were examined.
- Review full-speed playback for performance, then slow playback and every frame for anatomy, identity, silhouette, grip/contact, perspective, lighting, ink, shading, grain, lettering, effects, environment drift, foot sliding, limb warping, morphing, flicker and start/end stability. Check whether deliberate limited-animation holds read as intentional rather than stiff.
- Conform only accepted motion to the resolved project resolution and frame rate. Inspect interpolated frames for duplicated limbs, smeared outlines, melted markings, distorted faces, soft cel colours and temporal jumps; interpolation cannot repair bad animation. Do not blindly smooth deliberate impact/hold frames. Keep a clean master and conform report.
- Require PASS / FAIL / NOT VERIFIED for movement, temporal canon, scene cohesion, physical contact, camera, endpoint match, boundary, technical output and audio plan. Any critical FAIL blocks acceptance even if the image looks good in stills. Report exactly what fails, do not regenerate automatically, and obtain fresh authorization for the smallest viable correction.
- Deliver verified source and review files with clip IDs, settings, actual durations/frame counts, review status, known exceptions and approval record. Only explicit user approval locks motion or assembled clip. Previous keyframe approvals remain intact.

## Regression checks

The opening's approved pursuit includes coordinated fighting and a continuous acrobatic dodge, with the exact shot-specific approved choreography; do not convert it into a stationary pose montage. For the closing shot, use the approved CL09 K03 environment-driven lighting benchmark; the intact appleberry is carried in the right hand, mask remains on and no eating or electricity appears. Preserve the latest approved shot-specific state and record any unsynchronized story change rather than silently modifying the source files.


## Continuous episode assembly — user directive 2026-12-05

The user has authorized beginning the animation phase chronologically from the first story beat in Lebensborn; the six-second generator-charge work remains in progress and is not a prerequisite for opening animation. Reuse approved assets and do not regenerate completed art. The approved 120-second intro plays only once at the start of each 20-minute block of story animation, never between individual 30-second clips. Interpret the 20 minutes as story animation excluding the intro: 40 consecutive 30-second story clips, 72,000 story frames at 1280×720/60 fps, with 22 minutes total including the intro. Retain IN and CL numbering; the first block begins with the approved intro, then EP01 CL01 through CL40. Preserve the original approved intro MP4 and its documented technical exception; any conformed derivative is a separate asset.

Every 30-second boundary is a continuous story handoff, not a restart. Carry the actual accepted outgoing rendered endpoint, pose, action momentum, camera state, environment, lighting, props, effects and sound through the next clip, or match the established intentional cut. Record exact frame indices, source files and hashes, boundary motion and audio state, and inspect joined playback and frame-by-frame motion. Do not duplicate endpoint holds, automatically fade or restart music, rush story beats, or force unrelated action into a clip to meet its duration. Preserve continuous audio stems and remove overlapping duplicate frames in the working assembly only. Maintain 1920×1080 approved stills and standard 1280×720/60 fps story exports. Each render still requires its own complete approved prompt and go-ahead; animation-phase authorization does not authorize any specific render, change existing approvals, or authorize unverified footage.

Start at approved EP01 CL01 SH001 (00:00–00:12 story time): quiet nighttime forward dolly in Lebensborn, followed by SH002 (00:12–00:20) R03 approach, SH003 (00:20–00:27) first recognizable Wave reveal, and SH004 (00:27–00:30) upward transition. Keep Wave's identity concealed until SH003. Use approved endpoints and occupancy composites where appropriate, not empty plates as proof of finished story frames. The exact approved occupancy and dolly-end files must be recovered and verified before using them; no new image generation is authorized.

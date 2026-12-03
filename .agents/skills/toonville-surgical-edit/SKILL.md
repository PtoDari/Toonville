---
name: toonville-surgical-edit
description: Enforce exact preservation and strictly requested changes for every Toonville amendment, correction, plate revision and composite. Mandatory before any edit, including one-line fixes. Reject unauthorized changes.
---

# Toonville surgical edit skill

User directive (2026-11-30): All approved frames and plates do not need to be changed. Only change what the user says. Reuse existing approved assets. No invented text. This skill supplements toonville-continuity, README.md, STORY.md and WORKFLOW.md; it does not change visual or story canon.

## 1. Freeze the source
- Identify the exact user-selected frame/version and camera. For successive corrections, use the last accepted or explicitly selected draft, not a rejected generation, older approximation, or unrelated reference.
- Preserve approved plates, keyframes, characters, props and vehicles as immutable files. A requested amendment is a new version; never overwrite an approval. A new shot uses its exact approved camera plate and existing assets first.
- Open the actual source and inspect the relevant approved references. Record source path, dimensions, SHA-256 and approval status before any edit. Missing source means STOP, disclose the blocker and retrieve the correct asset; never reconstruct it from memory.

## 2. Define the edit contract before operating
- Record the user's exact requested changes as an allowlist. All other attributes are prohibited from changing, even if they could be improved: camera, geometry, spatial relationships, pose, anatomy, direction, scale, outfit, weapon, van, lighting, palette, text, typography, architecture and unrelated effects.
- Identify target objects by exact image location and continuity (e.g. left foreground fence along the scout's actual flight path, not the opposite gate). Check the preceding and following frames.
- Create and save a narrow full-resolution authorization mask BEFORE editing, independently of the resulting pixel differences. Include only the requested feature and its explicitly permitted effect footprint. Save protected submasks for overlapping characters, props or other features that must remain untouched. Hash the masks before execution; never expand them after viewing a result to excuse drift. If the requested effect needs a larger region, explain why and obtain new authorization.
- Preserve the current README master style and complete applicable job block in any generation/edit prompt. Show full prompt and obtain a fresh go-ahead for each send or retry. Approval of an asset does not authorize a different edit. Keep instructions out of visible artwork; no new text, labels, signs, logos or branding.

## 3. Method gate
- Prefer non-generative operations: existing alpha layers, rigid positioning, localized deformation, selective grading, masked effect overlays and exact compositing. Use existing approved vehicle states and character elements. No gratuitous changes.
- Never send an approved plate, full keyframe, or selected draft to a whole-image generator for a minor edit. Prompt wording such as "preserve everything else" is not a safeguard.
- If generation is genuinely necessary and separately authorized, isolate only the smallest relevant crop or element; do not supply the whole locked scene for reconstruction. Treat the output as a candidate patch, not a replacement image. If the tool cannot reliably restrict its input/output or the patch cannot fit the source, stop and explain; do not fall back to a full-scene redraw.
- Restore original pixels outside the predeclared authorization mask and inside protected submasks by exact compositing. Preserve the original resolution and format; no rescaling the base frame during a local edit. If a new camera or new asset is actually necessary, explain and obtain separate approval.

## 4. Mandatory verification before delivery

- For authorized animation or audio edits, also apply the [Animation and Motion Continuity Skill](../toonville-animation-motion/SKILL.md) and [Audio Continuity Skill](../toonville-audio-continuity/SKILL.md) as applicable. Protect approved source renders and the unaffected timeline; check adjacent frames, motion handoffs and audio cues without expanding the authorized edit scope.

- Apply the [Toonville scene cohesion skill](../toonville-scene-cohesion/SKILL.md) whenever characters or their lighting are involved. Evaluate source-matched illumination, physical integration and absence of independent glow. This gate never expands the user's authorized edit region or permits unsolicited corrections; if additional changes are needed, report them and request separate authorization.
- Recompute source SHA-256; it must match the recorded original. Verify authorization/protection mask hashes are unchanged. Run ../toonville-continuity/scripts/audit_plate.py on the original source, candidate PNG and predeclared authorization mask (use --kind revision for a local edit). The effective allowed region excludes protected submasks. Check protected pixels independently if needed.
- Require ZERO changed pixels outside the predeclared effective allowed region. A diff-derived mask, bounding rectangle covering the scene, missing mask, or unverified source is not a pass.
- Inspect the complete frame and a before/after crop at actual resolution. Confirm every requested change is present and correct, and no other feature has drifted, including inside the authorized region. Check anatomical orientation, trajectory, depth/occlusion, damage timing, vehicle identity, camera and existing signage. No invented text.
- Any failed critical check means REJECTED / NEEDS CORRECTION. Do not present it as a successful edit or ask the user to accept avoidable drift. Preserve failed outputs separately and provide their verified file information as required by continuity. Do not retry without authorization. If verification is impossible, mark NOT VERIFIED and explain.
- Deliver the actual result link, filename, resolution, status, compact inspection, mask and audit; retain source and output separately. Approval locks the new exact version, not any unrelated generative changes. Do not claim a pixel pass or a backup that was not verified.

## 5. Current regression case: K14A
Use the selected van-collision frame with the hole in the left foreground fence, intact opposite gate, established hover van, and scout back-first against the van with feet trailing toward the damaged fence. Requested changes: increase localized van impact damage behind the scout and add slight smoke from the damaged left fence. Freeze scout position, orientation, armour, rifle, speed lines, van design, camera, all signage and remaining surroundings. Preserve the character over the damage patch. Never reuse the rejected full-scene redraw. This case records the scope, not authorization to perform an edit.


## 6. Manual character marking repair — user directive 2026-12-03

**Manual marking correction and natural occlusion (user directive, 2026-12-03):** Use `LeftHand .jpeg` and `ChipOS(2).jpg` as the authoritative hand/implant design references, subject to written canon. Manually sketch/trace or retouch localized erroneous tattoos after separate correction authorization; preserve the source and every unauthorized pixel. The dollar sign belongs only in the anatomical left thumb/index web. Remove visible governor-chip depictions whenever the inside of the anatomical left wrist is not naturally visible. No watches, straps, bracelets, external mounts, or invented relocated markings. When the inner wrist is visible, use only the flush approved implant. Do not force visibility. If a localized correction is needed, use manual drawing, paint-out or approved-asset compositing rather than regenerating the whole sheet. Verify the actual result and predeclared mask; a pixel pass alone is not a visual pass. Earlier approved boards retain their exact recorded approvals, but errors must not be inherited as canon.

---
name: toonville-continuity
description: Enforce Toonville canon, exact prompt blocks, natural feature visibility, reference fidelity, immutable plates, approval gates, and immediate downloadable delivery for every image generation, edit, retry, plate, character element, and keyframe. Use before and after every Toonville visual production operation.
---

# Toonville continuity skill

Goal: eliminate avoidable retries without sacrificing canon. Do not trade accuracy for speed. Use this skill for all visual work, including one-line fixes and rejected outputs. It is a production gate, not a replacement for canon.

## 1. Establish the source of truth

**Mandatory animation preparation:** Follow the [Animation and Motion Continuity Skill](../toonville-animation-motion/SKILL.md) during chronological storyboard review and all future authorized motion work, and the [Audio Continuity Skill](../toonville-audio-continuity/SKILL.md) for advance sound planning and joined audio. These gates supplement, not supersede, the stills, plate and approval rules.

Read the current `README.md` (style, characters, objects, locations), `STORY.md` (beats and story state), and `WORKFLOW.md` (production order). Prefer the current repository over old attachments or chat summaries when available; record which versions were consulted. Only the user's explicit approval establishes new canon. If a new approval has not been synchronized, record it as pending synchronization; never silently rewrite existing canon. Written canon wins over reference-sheet errors. Keep frame-specific exceptions local to those exact assets.

For each job, identify the beat, camera/plate ID, asset type, character IDs, outfit, height, equipment state, lighting, action, reference files and approved versions. Reuse existing approved assets wherever they meet the requirements. If a required fact or reference is missing, ask one focused question; do not invent it. Do not re-ask established facts. Current production is stills, not video, until the user changes that instruction.

## 2. Preflight: resolve visibility before composing the prompt

Work from the actual pose, camera, clothing, and occlusion, not a desire to display all design details. Make a compact feature ledger with each one-sided detail marked **visible**, **concealed**, or **uncertain**. Resolve uncertain placements before generation. For visible features identify the anatomical side, viewer-relative side for this particular angle, exact position and extent. A closed fist, sleeve, mask, foreshortening or turned body may conceal a canonical marking. Never rotate a hand, change the pose, relocate, duplicate or expose a feature just to show it.

Ozzy (CHAR_001) guardrails (verify against current README):
- Height 188 cm barefoot; skin #9B7461; accent #6F00FF. Use the approved outfit and hairstyle for the beat.
- RIGHT temple only: vertical A, l, l, $, I, n; left temple bare. Balaclava hides hair, face tattoo, facial hair and nose rings.
- LEFT thumb/index web only: small black $ with one vertical stroke, never centered on the back of the hand or palm. If hidden, no visible tattoo.
- LEFT inner wrist only: governor chip flush with skin, never a watch, bracelet or external device. If the cuff or angle hides the inner wrist, it is not drawn.
- LEFT upper arm: leopard print, concealed by long sleeves.
- High Power: across upper chest, High on his right; main outfit collar exposes letter tops only. Small thin chain.
- Gold nose rings in both nostrils when uncovered. Mask flag on its LEFT side immediately below the eye opening, only if that side is visible.
- Staff: use exact approved retracted/extended/absent state; left hip or left hand as canon specifies; rigid, never bent.

Dr. Heyes: RIGHT cybernetic hand and forearm, RIGHT bicep Rod of Asclepius; LEFT bicep red patch, LEFT chest awards, lower chest centered emblem. Do not invent crown helmet design. Other characters: derive complete checks from README, not memory. For all figures inspect limb count, joints, plausible perspective, five fingers per hand (occluded fingers need not be visible), and props' contact/placement. In a front view the character's right is the viewer's left; re-evaluate for each turned or rear view. Never mirror artwork to change direction if it reverses one-sided features.

## 3. Choose the lowest-risk operation

**Mandatory scene-cohesion gate:** Follow the [Toonville scene cohesion skill](../toonville-scene-cohesion/SKILL.md) before prompting, while compositing and at final inspection. The approved environment determines every character's lighting and shading; no independent character glow. A pixel-perfect background does not excuse pasted-on lighting, false contact or mismatched exposure. Preserve all source approvals and separate authorization for any background changes.

**Mandatory surgical-edit gate:** For every amendment, correction, plate revision or composite, follow the [Toonville surgical edit skill](../toonville-surgical-edit/SKILL.md). Freeze the exact source, predeclare and hash the narrow authorized edit mask and protected areas, reuse approved assets, and require zero unauthorized changed pixels. Never use whole-frame generation for a localized change. The user's requested changes are the exclusive allowlist.

1. Reuse an exact approved asset when it fits.
2. For scale, positioning, masks, flat-grey cleanup, or localized lighting, use deterministic editing/compositing where appropriate; do not regenerate the whole scene.
3. For new poses intended for locked-plate compositing, generate an isolated character on flat chroma green #00B140, using approved turnaround/pose references and the current README compositing block. If the character or prop contains green that would key out, obtain approval of an alternate key colour before generation. Character sheets, object sheets and standalone medium/action poses retain their own README background rules (normally #808080). Check for green edge spill and lost costume pixels when extracting the character. No scenery, physical background objects, ground shadow, reflection, captions or duplicate figure. For interactions, describe an imaginary contact plane and derive the exact contact position and camera perspective from the actual plate. Do not attach the background plate to a character-only generation.
4. For visual errors on a character, repair the smallest affected region on the character element only. Show a complete correction prompt and obtain a new go-ahead. Do not silently run an extra generation. If the same defect recurs, change the method (e.g. permitted local paint-out for a misplaced marking, rather than another full redraw); disclose limitations and request authorization. Do not keep repeating the failed approach. User directive, 2026-12-04: fix everything that can be fixed by hand first, with no generator (paint-outs, lettering or markings copied from approved art, cut-outs, cleanup, grading); propose a regeneration or generative edit only for what can't be fixed by hand.
5. For plate revisions, preserve the immutable source; prefer localized deterministic changes on a separate copy. A generative revision must be separately authorized, isolated to the intended edit, and composited over the source when possible. Never send an approved plate or finished keyframe for whole-image generative reconstruction. Do not use a rejected result as the primary reference for a new retry unless explicitly instructed.

## 4. Build and validate the prompt

Every Toonville prompt includes the current README master style line, reproduced below as synchronized on 2026-11-29. Re-read README before each prompt; if this copy ever differs, README wins. Do not regenerate or restyle previously approved assets merely to match a new style. The user reaffirmed the 2026-11-23 shonen style and chroma-green compositing standard on 2026-11-29.

Current master style line:

```
Style: shonen anime, sharp ink lines, bold two-tone cel shading, strong colour contrast, fine film grain. 1990s anime screencap aesthetic, hand-drawn cel shading, subtle film grain, warm muted color blocks, nostalgic lighting, clean ink outlines. Core palette: navy #09102E, deep teal #084558, cobalt #2F91DB, violet #5251B9, cloud white #DEE7E8.
```

Order: subject (action, camera, visibility ledger expressed as clear shot instructions, equipment, story moment), then each exact character description, then the full job block from README with only its permitted substitutions. If the job block contains a character-description slot, fill that slot with the exact description; do not duplicate the long character description elsewhere unnecessarily. Retain canonical descriptions even for concealed anatomy, but make the subject explicitly state which features are occluded and must not be drawn. No unapproved shortening, rewording, hex changes, camera-rule changes, LoRAs or trigger words. Do not name existing series, characters or artists as style references. Use backups only under the user's allowed conditions.

Before showing the prompt, confirm the master line is verbatim; the entire job block is intact; every required character description and skin/accent value is present; swaps (mask, outfit, staff, lighting, camera) are permitted; no conflicts with the shot's visibility ledger; correct references are available. In scene shots derive quiet/tension/climax and the relevant accent from STORY; for post-rain shots use README's exact after-rain line. Do not add effects just because they are part of a character's powers.

Show the complete prompt in a copyable code block. Wait for a fresh explicit user go-ahead for each generation, edit, inpainting or retry. A changed prompt needs new approval. Do not confuse approval of an asset with authorization to send the next generation. Use exactly the approved prompt and reference selection when the tool supports them; if the tool cannot guarantee exact prompt transmission or reference selection, disclose that limitation rather than claim verified compliance. Do not generate silently.

## 5. Lock plates and composite

An approved plate is immutable, camera-specific source art. Keep original and separately approved production versions. All finished story frames are lossless PNG, 1920x1080, 16:9. Never stretch a character to fit the frame; preserve proportions and use the size chart and plate's perspective. If a production resize changes framing or proportions, disclose it. Composite the isolated character onto the exact production-resolution plate with an actual alpha mask. Do not modify any pixel outside the union of the composited elements' actual masks. Ground shadows, reflections, haze, or glows that extend outside the mask require separate plate revision approval. Match contact points, feet, character scale, eyelines and lighting to the prior keyframe. A different approved camera requires a cut, not a morph. Do not alter an approved keyframe.

Run `scripts/audit_plate.py` on the source plate, composite, and full-frame alpha mask. For a separately approved localized plate revision, use the authorized edit mask instead and label the audit as a revision, not a character composite. Zero changed pixels outside the mask is required. A pixel audit is not visual approval. If files or the actual mask are missing, report NOT VERIFIED; never claim PASS. No invented hashes, dimensions, approvals or download paths.

## 6. Inspect every output before acceptance

Inspect the actual generated image at full size, zoom into hands, face, markings, lettering and props. For a sheet, check each view separately. Check: master style (shonen anime, 1990s anime screencap aesthetic, crisp near-black character contours heavier at the silhouette, no character hatching, bold two-tone cel shading with one hard-edged shadow tone and small crisp highlights, fine film grain, character-owned black/highlights/accent; environment line and hatching rules remain unchanged); identity and outfit; anatomy and orientation; visibility ledger; prop shape/state; camera and lighting; environmental geometry; lettering and symbols. For a composite also inspect physical contact, scale, cutout edges and pixel audit. Mark each critical item PASS, FAIL or NOT VERIFIABLE; do not count invisible features as missing or claim five fingers visible through a fist. If a critical feature fails, reject the draft and propose the smallest correction; do not send it until authorized. Only the user can accept a frame-specific exception, which must be recorded without altering general canon.

## 7. Deliver immediately — including rejected generations

After EVERY image generation, edit, inpainting and retry, immediately provide a working link to the actual generated file, filename, actual pixel dimensions, status (DRAFT / NEEDS CORRECTION / APPROVED), and concise inspection findings. Put the download link FIRST in the text following the generation, even for a failed result. Never wait for approval to provide the file. If the runtime cannot verify a downloadable path, say so instead of inventing one. Preserve original output and make any resizing/format conversion a separate file. Do not claim approval before the user grants it.
Every artwork delivery also names its asset classification, one of FRAME, KEYFRAME, PLATE or ELEMENT, with its download link, approval status and continuity verification (user requirement, 2026-12-05). Every generation and every approved image gets a download link and its proper asset name, whether it's an element, a frame, a keyframe or another asset type. Reuse approved assets first, work in story order, and make no redundant assets or unnecessary intermediate keyframes. The download is the file itself, attached in the conversation (SendUserFile), never a link to another site such as GitHub (user, 2026-12-05).

After user approval, archive the exact approved artwork without re-encoding where possible, supply the approved filename and download link, and give a concise next step. Record each plate, character element, keyframe and video approval separately. K/KF means keyframe; do not count standalone elements or ordinary plates as finished keyframes. Record source filename, version, camera, approval date, known exceptions, exact prompt, settings/seed if available, and verification evidence. Follow WORKFLOW naming; retain established IDs and avoid renaming existing approved assets unnecessarily. Tell the user exactly what must be added to README/STORY/WORKFLOW after canon changes. State whether repository synchronization actually happened. Keep a backup list for phone/iCloud storage; do not claim to have saved to the user's device.

## 8. Current pursuit retry example (shot instructions, not a complete prompt)

For the proposed frontal sprint: left arm forward, right knee forward; both cuffs cover wrists, natural running fists conceal the left thumb web, collar conceals chest lettering except its tops, balaclava conceals face details. Left-side flag immediately below eye opening if visible. No external wrist accessory, staff, energy discharge, scenery or ground shadow. Use the approved masked no-staff turnaround, not the rejected sprint, as primary identity reference. Use the exact full character description and current shonen/chroma-green compositing block from README, with camera and copper lighting from the approved AL002 tension plate. The already approved running element remains valid; do not regenerate it solely to change its background or style. Check the actual running angle and plate route before compositing. This example does not authorize generation.


## Mandatory anatomical correction overlay — approved 2026-12-05

Follow [toonville-anatomical-overlay](../toonville-anatomical-overlay/SKILL.md) on every uploaded or generated Ozzy visual before approval. Inspect the left thumb-index web dollar tattoo and flush left inner-wrist governor chip, respecting natural concealment. For wrong, visibly missing, mirrored, malformed or uncertain anatomy/placement, provide a separate deterministic correction sketch on an annotated copy (red = wrong; green = verified correct or labelled intended target; dashed blue = concealed; arrow and side label = exact target only when established). Never change original pixels for an inspection overlay, force hidden features into view, or invent uncertain anatomy. Obtain a separate approved canon-compliant prompt for actual edits/generations. Record visibility, defect, intended correction and verdict. Wrong placement is not accepted as anatomically correct.

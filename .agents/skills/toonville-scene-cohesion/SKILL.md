---
name: toonville-scene-cohesion
description: Mandatory environment-driven lighting, shading and physical scene integration for every Toonville character in every background. Reject independent character glow, mismatched illumination, floating feet, false contact and pasted-on silhouettes. Enforce alongside continuity and surgical edit skills.
---

# Toonville scene cohesion

User directive, 2026-12-01: "Every character in every background should reflect cohesiveness. No character has their own ‘glow’. The environment will provide the lighting and shading."

This is a project-wide acceptance gate, not a preference or a rule limited to Ozzy. Every character, creature, outfit and carried prop must appear to exist in the same physical scene. Apply before prompts, during compositing and before delivery. Apply to animation when animation production is authorized. README.md, STORY.md and WORKFLOW.md govern canon; the continuity and surgical-edit skills remain mandatory.

## 1. Read the actual scene first

- Inspect the exact approved camera plate and preceding approved keyframe, not just a location sheet or remembered description. Confirm scene moment (quiet, tension or climax), character position, scale, camera angle, perspective and depth.
- Make a shot-specific lighting ledger: actual visible or established light sources, direction relative to each character, colour, relative intensity, shadow direction, local ambient fill, reflected colour, distance from lights and atmospheric depth. Sample nearby surfaces as useful; do not treat a bright sign's pixel colour as a universal skin or clothing colour. Record estimates as estimates.
- The plate is the authority for illumination. In quiet scenes, characters retain canonical material colours under the plate's existing lights; the signature accent is not a light source. In tension or climax, use only the environmental reaction established in STORY.md and the approved plate. No invented lights, halos, auras or powers. Actual story-authorized emitting sources (such as a plasma beam or a sparking implant) may emit only when the beat calls for them; they do not license whole-body glow.
- For isolated sheets on plain grey, follow the sheet lighting block. For character-only green-screen elements, match the intended plate's lighting without attaching or regenerating the background. Preserve the exact README style and job block; fill only permitted slots and put shot-specific constraints in the subject. Show the complete prompt and wait for a separate go-ahead for each generation, edit or retry.

## 2. Integrate, do not paste

- Reuse approved artwork wherever suitable. Never modify an approved character master, plate or keyframe. Prepare any needed grade as a separate working character layer, preserving pose, anatomy, ink lines, canonical materials and identity.
- Match the local exposure, shadow depth, colour temperature, directional highlights and reflected colours of the environment at the character's actual position. Brightness and contrast must be believable relative to nearby surfaces and other figures in the same light. A character in a dark passage must not retain studio-bright skin, clothing or a rim from an absent light. As a character recedes into shadow, illumination falls naturally; do not simply outline them in a bright accent.
- Use crisp hard-edged two-tone cel shadows and the established master aesthetic. Keep highlights small and justified by a source. Do not add an outline glow, uniform rim, artificial halo, independent spotlight, indiscriminate bloom or all-over colour wash. Separate source-authorized electrical or plasma effects from ordinary reflected light. Bloom belongs only to actual emitting sources allowed in the shot.
- Prefer non-generative, alpha-masked tonal and colour adjustments to the working element where sufficient. Use selective correction rather than a global recolour that destroys material differences, lettering, markings or ink. Remove green-screen contamination, bright fringes and matte seams while preserving hair, limbs and garment edges. Do not use a whole-frame redraw to achieve lighting cohesion.
- Match feet to the actual ground plane, perspective, depth, proportions, eye lines, contact and occlusion. A hand holding a fruit or touching a generator must physically meet it, not pass through or float past it. The front/back ordering of fingers and prop must be credible. Grounding and lighting must work together; an exact pixel audit alone does not make a believable anime frame.
- Ground shadows, reflections, atmosphere or light spill outside a character's actual alpha mask are background modifications. If needed for convincing integration, propose the smallest separate plate revision and obtain explicit authorization and approval per README and the surgical-edit skill. Never silently add them to an approved plate or keyframe. If the shot cannot look cohesive without such a revision, stop and explain that specific blocker.

## 3. Mandatory final visual gate

Inspect the complete 1920x1080 candidate at viewing scale and relevant crops at full resolution. Compare against the original locked plate and adjoining approved shots. For each visible character record PASS, FAIL or NOT VERIFIABLE for:
- Shared source direction and colour; correct shadow orientation, hardness and relative strength.
- Local exposure, ambient fill, depth and material rendering; no independent glow, unjustified rim, bright cutout edge or leftover chroma spill.
- Believable feet, scale, perspective, grip, contact and occlusion; matching line work and grain without restyling approved artwork.
- Story-authorized effects only; no unsolicited text or visual changes.
- Locked source hash and zero changed pixels outside the actual authorized mask, using the continuity pixel audit. Approved separate plate revisions must have their own predeclared edit and protection masks, audit and approval.

A visual FAIL is a failed frame even if every unauthorized background pixel is unchanged. A missing source or unverifiable visual check is not a PASS. Reject avoidable lighting/physical-integration defects, retain drafts, disclose specific failures, and request separate authorization for the smallest repair. Do not automatically regenerate. Only explicit user approval locks a new version. Past approvals remain intact; this rule does not authorize retroactive revisions.

## 4. Future motion continuity

Apply the [Animation and Motion Continuity Skill](../toonville-animation-motion/SKILL.md) to body mechanics, camera and cross-clip visual handoffs and the [Audio Continuity Skill](../toonville-audio-continuity/SKILL.md) to continuous environmental sound and cue timing. This does not authorize animation or additional visual effects.

When video production is authorized, the same environment-driven illumination must follow the character's movement between real light pools, including entering shadow. No flickering exposure, travelling personal spotlight, drifting rim or self-lit clothing. Review start/end references and intermediate frames for lighting, contact and depth consistency, with the same canon and plate protections.

## 5. Regression example: CL09 K03

The first closing composite looked like Ozzy had his own light. The user preferred the darker, scene-cohesive example in which the alley's cool white and coloured environmental lighting shapes his jacket and figure. This is a lighting-quality benchmark, not permission to regenerate a locked scene, replace a plate, or approve a particular file. Preserve the balaclava, intact appleberry in his right hand, quiet story moment and absence of electrical discharge. Use the actual approved alley plate and authorized character layer; grade the character to the local light. Any additional cast shadow or reflection outside the character mask requires the separate approval path. Do not infer final keyframe approval from praise of lighting alone.

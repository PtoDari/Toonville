# LC-01 — Final location continuity audit (draft)
Date: 2026-11-26 (America/Denver). Owner approved overhead V03, not yet overall location design. No new generation or plot change in this audit.

## Sources and authority
Live GitHub main: README blob ad932e7a0a04c971d67fc1d12cc3f892bbed534b; STORY bcbec2ec274a5d4970c7f59640ff51f471255ecc; WORKFLOW 10566aa4d2c04989cb2cdfbbe3d8dae747bf0568; prompts b925fdcf8e6e1e22bc8dbe0133c8ab394d24d5e8. Latest overhead approval record verified. Reviewed A and D directly from GitHub (blob SHAs b13a9b731ea490209e9d8ba76965e06b33f20ff5, 5c1055272d897e0b2f63dc68a711a4d443eb92ca); earlier Wave view a1f30f985f085dbece3ebd7813934c44514116ba; F from local MW-01 gallery PNG because GitHub returned no image bytes. B/C/E/G/H visually reviewed in conversation. Local canon technical coordinates and verification reports read. Original source hashes recalculated; existing recorded values match. Corrected docking and operation reference documented in README but not re-inspected; not stored in current repo. All eight view categories have references, not calibrated camera reconstructions or locked plates.

## Architectural canon
20 × 30 m, 9 m ceiling, eight upright closed pods, four on each side, Wave R03 third on right from entrance. Eight recessed round pale-yellow lamps, one above each pod. Single central grate row. Centered glass entrance 1.83 × 3.05 m. Left wall panel beside L04, right wall lift near rear opposite panel; lift door 1.52 × 2.44 m; car 2.5 × 3 × 3 m. Upper gallery 20 × 3 m, underside 4 m above chamber floor, centered opening 3 × 4.5 m to MW-01. MW-01 local size 20 × 12 × 4.5 m; horizontal transform LC x=MW x, LC y=−MW y. Absolute vertical floor datum, slab and rail thickness/height remain TBD. Technical vector geometry governs over visual variations.

## View audit
| Camera | Reference and known differences |
|---|---|
| A | Original wide: six pods visible, legacy ring/strip lights, lower apparent ceiling, additional side grates. |
| B | Corrected reverse: eight pods; six visible ceiling lights; panel details, corridor lighting, gallery geometry not exact. |
| C | Wave stasis: left chip visible, closed eyes, combat skin and headphones down; neck circuit extension, collar integration ambiguous, hands/feet cropped. |
| D | Original wall panel: correct general arrangement; controller differs from approved object sheet; later corrected docking reference not re-inspected. |
| E | Closed lift: side placement intended, exact dimensions and mechanism not independently verifiable. Interior not shown. |
| F | MW-01 gallery: eight pods and eight lights visible, generic terminal/lift rear-wall placement, exposed pipes, elevation not measurable. |
| G | Entrance: two rows of warm corridor lights rather than single white row, pull-like door hardware. |
| H | Preferred V03: eight pods, consoles inward; lift and panel incorrectly on rear wall, pod geometry not verified, oblique presentation. V01 retained; V02 rejected. |
Earlier Wave wide shows second pod on right instead of current R03; written assignment wins. V03 generated without separate prompt approval; owner subsequently explicitly approved the result. No changes to previous images. All visual exceptions apply only to exact approved artwork.

## Lighting and character continuity
Steel #4E7498, back wall #2A5177, pod fluid #A8CEE0, strips #8D58CF, consoles #204590 / #646CA0, ceiling lights #FFFFDB, floor #7190BB, grates #081D36, corridor panels #EFEEF0. Quiet: soft reflections; tension: consoles and strips flash the relevant character accent; climax: accent reaches glass/floor and remaining room dims. Tension/climax shot plates not approved. Wave skin #9C6C4E, accent #8B6508, com chip left only, combat skin SKIN_009, collar-docked headphones, eyes closed. Actual character anatomical checks limited by crop. Wave release sequence unchanged; no action inferred from routes or artwork.

## Independent route recheck
Polyline lengths and minimum distance to eight provisional pod rectangles and panel recalculated using coordinate JSON. Open doors and walkable grates assumed.
| Route | Length m | Min equipment distance m | Collision |
|---|---:|---:|---|
| PATH-LC01-01 | 22.90 | 1.60 | No |
| PATH-LC01-02 | 36.00 | 1.15 | No |
| PATH-LC01-03 | 37.50 | 1.50 | No |

These are centerline checks only. Camera heights/lenses, physical clearances, hardware, exact pod spacing/height, rail/slab details and vertical translation are TBD.

## Local source integrity inventory (SHA-256)
- `LC-01_CAMERA_MOVEMENT_COORDINATES_DRAFT.json` — `15b231cffff03f292d5be35480ac801d76fd9816c6ccf91fd1180227844868d3`
- `LC-01_CAMERA_MOVEMENT_VECTOR_CANON_APPROVAL_2026-11-26.md` — `44951749e58a627255d0415e166bb0ffa9635c7a38ec7bd98f7d7bdac687905e`
- `LC-01_CAMERA_MOVEMENT_VECTOR_PROPOSED.svg` — `ac50c85f79b1a8f5bc8f222bf852b4a35025b4496f91bbcfb64b28adeec75a9a`
- `LC-01_CAMERA_MOVEMENT_VECTOR_PROPOSED_1920x1080.png` — `312cdfae823e8cc36282ea9541f8d1b7c581f3aec85bbe5d5a3cdc16ce497e19`
- `LC-01_CAMERA_MOVEMENT_VERIFICATION.md` — `b78bd19747c06946f79a536034ca687904e416459966943ba5c4da0723f1edd9`
- `LC-01_CAMERA_MOVEMENT_VISUAL_1920x1080.png` — `f8c4bfa7be4166ed21715178b214e1f9d4332400e0ebfa4766e48fd997b00ddd`
- `LC-01_CAMERA_MOVEMENT_VISUAL_CANON.png` — `d2e7e0afe9c78a724d817c78a6e7cc2dc34744c7fe8526e91ddf06bd410370e7`
- `LC-01_CAM-G_ENTRANCE_CLOSED_NIGHT_1920x1080.png` — `fe20dd3be4b17c25814b299fb52b3ec31ba2bf6cba6245fb607ccb1a7faf7f35`
- `LC-01_CAM-G_ENTRANCE_CLOSED_NIGHT_CANON.png` — `a7f0cd0e25a2d627029b4672cf50d9c5f525f09862ae0fc5633c654dca7abc2a`
- `LC-01_CAM-E_LIFT_CLOSED_NIGHT_1920x1080.png` — `b5a1898259717cae1d0cf8cf4913dbea7cea5df8d087fe6a0989a917e81282e1`
- `LC-01_CAM-E_LIFT_CLOSED_NIGHT_CANON.png` — `b150f73bcdd83efc0f3903b28d922913bd6e0a1452026037de3aa81f5ae5eedc`
- `LC-01_CAM-H_OVERHEAD_NIGHT_1920x1080.png` — `99d64685b9606ee077acf3acac9a52bb4d954b46200ea5c89d9bdb19d100151b`
- `LC-01_CAM-H_OVERHEAD_NIGHT_CANON.png` — `f2abaae42caf1a77f91d8399d5f829f9f8b5bc4c27195b915e3c081ad148d23d`
- `LC-01_CAM-H_OVERHEAD_NIGHT_V03_1920x1080.png` — `24fe96c870b99a1220ab0389127c7a015f778ece338a5e8b13dab5e3224ed9e1`
- `LC-01_CAM-H_OVERHEAD_NIGHT_V03_CANON.png` — `fed0a4e3fde927cbbc4b8f373d704602211113bec73b267e7c4605bf5010b0ec`
- `LC-01_LONGITUDINAL_SECTION.png` — `d0259f628a498b2afd453fa4d1df83ab941bf41b07226657abd3f4bdce1ed754`
- `LC-01_LONGITUDINAL_SECTION.svg` — `44c2e38126177f3c27ca10ee5ba97e4f64cb91a17a8354d2d6b81930fd471fe9`
- `LC-01_MEASUREMENT_VERIFICATION.md` — `c2f551fc69d3f05db08ce88ef86c437d3e65bfd2335b09c9e06c38877237d482`
- `LC-01_METRIC_COORDINATES_DRAFT.json` — `d24731b885b7148e36c2978eb417fff7fd80debb0e1ff2102c851213624bbf96`
- `LC-01_PRECISION_BLUEPRINT_CANON_APPROVAL_2026-11-26.md` — `7677ac384a8dae3f6e454b1c0d74ef3e4f054f3e1dd1030dd385db6a7374e935`
- `LC-01_PRECISION_BLUEPRINT_PROPOSED.svg` — `a062aaa1ddbc87902e34a8fb1ff928b53495525ca49cf846c3eb9cdc480faa88`
- `LC-01_PRECISION_BLUEPRINT_PROPOSED_1920x1080.png` — `0c11b005387e2aabe921fbe30f330103801bf1e0368c10f1e28ed054d54ffbef`
- `LC-01_CAM-B_REVERSE_NIGHT_1920x1080.png` — `6f53070d8a4caea504a2a1dd8ca53281a6843eaa92878d0b6298f5ee55710c6d`
- `LC-01_CAM-B_REVERSE_NIGHT_CANON.png` — `68a97e3dd910507ec287f70e110cf343b7de900995a4cfdd688ff632f8e0338f`
- `LC-01_VISUAL_BLUEPRINT_1920x1080.png` — `90c5ac9f92821c71f3098b7726cbcc5752170c2d60c0085f79bb8f79b7219e6c`
- `LC-01_VISUAL_BLUEPRINT_CANON.png` — `c38b6cf9d4bce69488665f505d77d7554553240a3c33ceb08b9c3f7a069c73a9`
- `LC-01_CAM-C_WAVE_STASIS_NIGHT_1920x1080.png` — `06c4c0939add26ec2762734222a948807ae930063c969dee52ec1a4557862068`
- `LC-01_CAM-C_WAVE_STASIS_NIGHT_CANON.png` — `c36a18eec2301c8c4f319ba047b8876d566b4a1ec362e8b7922c0dbb87532c49`

## Decision gate
Recommend approval at location-design level with all documented visual differences and TBDs retained. Not an assertion of full visual continuity or engineering accuracy. Technical sources and new PNG binary uploads to GitHub remain unverified; some existing references are in GitHub and some in conversation/local files. Style conflict between older project instructions and newer README remains to be reconciled; do not blend styles or alter canon without owner direction. Future generation must use separately approved full prompt. Lift interior, hidden corridor/passage and scene-specific reactive-state plates remain separate production tasks where needed. Full series backdrop and storyboard/shot plates are not approved by this location decision. No GitHub edits made for overall location approval pending owner decision.


## Final owner decision — 2026-11-26 (America/Denver)
The user explicitly replied “Approved” to the final LC-01 location continuity audit. The containment chamber is approved at location-design level: established nominal architecture, aesthetic, palette, reactive lighting rules, eight visual reference categories (H revision 03 preferred), precision blueprint, camera and movement guide, MW-01 horizontal gallery alignment and Wave’s quiet stasis reference. This decision supersedes the pending status in the historical audit above. All original artwork, documented exceptions, rejected revision 02 and provisional/TBD details retain their previous status. No new plot event, lift operation, character-specific movement, calibrated camera geometry, physical clearance certification, locked shot plate or overall backdrop approval follows. Lift interior, separate corridor, reactive-state plates, style instruction reconciliation and incomplete repository asset backups remain separate tasks. The corrected docking and operation reference was not directly reinspected in the audit.

# Toonville workflow: from idea to finished clips

This workflow takes Toonville from an idea through approved character, prop and location assets, storyboards, stills and finished 30-second video clips. Each clip follows the README's 30-second, 1280×720, 16:9, 60 fps specification. Longer installments are assembled from multiple clips and scenes; do not compress the long-form story into one clip.

Work through it top to bottom, because each stage needs the one before it. Tick every box: a character, object, location or shot isn't done until all of its boxes are ticked.

[README.md](README.md) is the single source of truth for the style. Every prompt is built in its order: the subject, then each character's style block, then the job's style block, word for word. No prompt goes to OpenArt, Higgsfield or any other generator until it has been shown and given the go-ahead.

For every generation, edit, inpainting or retry, show the complete prompt in a copyable code block and obtain its own go-ahead. If the prompt changes, show it again for approval. Before sending, check the master style line, all character blocks and the full job block. After generation, report checks view by view, including correct anatomy (five fingers per hand), joints, left/right placement, lettering, object construction, canon style and colours. Reject failures; only the user's explicit final approval makes an asset canon. Save approved files and record known exceptions without changing the written canon.

## Approved hybrid style gate — 2026-12-03

**Approved 90s-dominant hybrid style (2026-12-03):** Traditional 1990s cel anime and comic-book inking dominate the visual identity (approximately 80% visual emphasis); restrained shonen influence supports expressions, combat choreography, movement and power effects (approximately 20%, not a generator setting). Use the original master style line followed by the approved Visual direction line, then the applicable job block's remaining lines. Preserve every palette hex, environment, camera and lighting rule. Action effects belong only in appropriate action shots; neutral sheets remain clean, flat mid-grey, without forced effects. Previously approved art remains intact; historical style references are not current prompt instructions.

```text
Style: 90s cel anime with comic-book inking, fine film grain. Core palette: navy #09102E, deep teal #084558, cobalt #2F91DB, violet #5251B9, cloud white #DEE7E8.
Visual direction: traditional hand-drawn 1990s anime screencap aesthetic, nostalgic lighting, warm muted colour blocks, sharp ink lines and bold two-tone cel shading, with restrained shonen anime influence.
Characters: bold black ink #030308, thick tapered contours, thin crisp interiors, selective hatched shadows; flat cel colour, one or two hard-edged shadow tones, solid spotted blacks, expressive eyes and defined hair clumps; skin [SKIN HEX]; signature accent [ACCENT HEX]. Characters alone own pure black, top highlights, accent.
```

The README's exact job-specific wording governs each prompt. Do not add action effects to neutral sheets. Do not reinterpret existing locked assets. Show every complete new prompt before its separate generation approval.

## Asset relevance gate — mandatory (2026-12-03)

**Asset relevance rule (user confirmed 2026-12-03):** An approved asset's existence does not require its inclusion in every image, reference sheet or scene. Use only assets relevant to the outfit, action, environment and purpose of the image. Respect natural occlusion. Never force an asset into view, duplicate it or change its placement to demonstrate continuity. Canon governs accuracy, not mandatory visibility. Attach only relevant references; do not turn the asset library into a compulsory visible inventory. Do not repeat already approved detail panels unless needed for the sheet's purpose. All required character and job style blocks, anatomy and separate approval gates still apply.

- [ ] Before prompting, identify the purpose, select only required assets and their state, and mark other assets absent or naturally concealed. Do not attach unrelated references.
- [ ] Reuse approved material; generate only missing views or changes. Keep separate approvals for each generation/edit/retry. Assemble boards and labels in layout editing.
- [ ] After generation, verify correct relevant details and natural occlusion; reject forced visibility, duplicated props, invented placements and unrelated changes. Existing detail references remain available without having to be reproduced.

## 1. Setup

Do this once, and again whenever something changes.

- [ ] **Base model:** one base model chosen for the whole series and recorded in the README, so every still comes from the same model.
- [ ] **Settings:** fixed and recorded in the README, and the same for every still: sampler, steps, guidance (CFG) and clip skip, where the generator shows them.
- [ ] **Video spec:** every video is 30 seconds long, 720p (1280×720), 16:9, at 60 fps (1,800 frames total), as in the README's [Video spec](README.md#video-spec).
- [ ] **Frame size:** every story still, keyframe, storyboard frame and plate is 16:9. Generate at the base model's 16:9 size and upscale every still the same way to 1920×1080. Sheets keep their own sizes as references, but any sheet that appears in a video gets a 16:9 version at 1920×1080. Screen shots (live streams and video calls) are generated at 9:16 and placed in the 16:9 frame in editing.
- [ ] **Folders and names:** set up as in [Files and names](#files-and-names).

## 2. Each character

Do this for every main character before they appear in any shot.

- [ ] **Profile:** name, age, height, skin tone and accent colour, hair, face, tattoos and marks, outfits. Hex codes are sampled from reference images, not guessed. The profile goes in the character table and their README entry.
- [ ] **Style blocks:** their character style block, a sheet note for anything that must stay on one side, and a short backup, all in the README.
- [ ] **Turnaround sheets:** one for each outfit and hairstyle (turnaround sheet block), with front, three-quarter, both side profiles and back. Separate unarmed and equipped boards for weapon-carrying characters. Use the detailed design board standard, including only purpose-relevant details and reusing approved source panels.
- [ ] **Ozzy equipped board:** **Dual-state Ozzy equipped sheets (2026-12-03):** Keep the separate unarmed board. Every weapon-equipped outfit board includes both states, not both on one figure: five neutral full-body views (front, three-quarter, both profiles, back) with PROP_001 fully retracted to 30 cm at anatomical left waist, both hands empty; five corresponding orientations with the staff extended to 150 cm in anatomical left hand, naturally held or in combat-ready/attack positions, right hand free for natural posing. No duplicate staff, no waist staff in extended poses, no mirroring, no invented holster, no bending. Natural occlusion is correct. Match scale and lighting; retain the approved staff construction. Include only necessary waist/grip details, reusing existing object and character sheets rather than repeating unrelated panels. For scenes, choose absent, retracted or extended according to the story moment.
- [ ] **Headshot sheets:** one for each hairstyle (headshot sheet block).
- [ ] **Expression close-ups:** their default expressions, turned so any one-sided feature faces the camera.
- [ ] **Object sheets:** one for each object that belongs to them (step 3).
- [ ] **Check and save:** every sheet checked against their README entry, with known differences listed, and saved to `characters/<name>/`.
- [ ] **Size chart:** added at their height.
- [ ] **Reference sheets:** their best canon sheets picked out to attach as image references, where the generator allows it. This project doesn't use LoRAs for now.

## 3. Each character's objects

These are the things a character carries, wears, uses or is known by, such as a phone, a bag, a weapon or a car. Props that stay in one place belong to that location instead (step 4).

- [ ] **Object list in their README entry**, with each object's:
  - what it is and what it's made of
  - colours as hex codes
  - real size in cm
  - where it's carried or worn, and in which hand
- [ ] **Object sheets:** one for each object (object sheet block), with front, side, back and top views plus one view showing the owner's scale relationship to it. The owner holds handheld objects; for vehicles or objects too large to hold, show the owner seated on or using the object instead, with the object sheet block's vehicle line in place of the hand view.
- [ ] **Check and save:** each sheet checked against the list, with known differences listed, and saved to `characters/<name>/objects/<name>-<object>.jpg`.
- [ ] **Approval and canon record:** only the user's final approval makes the design canon. Record the approved specifications, asset ID, sheet status and any known drawing differences in the README; the written character and object rules remain authoritative where a sheet has a visible error.

## 4. Each location

- [ ] **Entry in the README's Locations section:**
  - its name and what happens there
  - day, night or both
  - its main light source and that light's colour, which becomes every character's rim light there
  - where characters stand (the calm open area)
  - its reactive surfaces: signs, glass, puddles, banners, leaves
- [ ] **Location sheet:** an establishing wide shot, the reverse angle, and each camera position its shots will use, low or aerial and wide angle as the style asks. It uses the all-in-one block without the Characters line, keeping only the Night or Day line, or the Night line after the rain for a place shown just after the rain, with a Day set and a Night set if both are used.
- [ ] **Scale:** a doorway or another object of known size drawn in, so characters can be placed at their size-chart heights.
- [ ] **Reactive states:** for each scene there, the state the story moment calls for (quiet, tension or climax), using the accent colour of the character the scene reacts to.
- [ ] **Save:** saved to `locations/<location>/`, with known differences listed.

### Backdrop approval gate

- [ ] **Complete the backdrop aesthetic before storyboarding:** do not write a storyboard or shot list until the visual design of every location needed for the planned story is established, its reference material has been reviewed, its environment and lighting rules are recorded in README.md, and its required location sheets are complete and approved. If a location still depends on a reference the user has not supplied, pause that location's design and do not treat the backdrop as complete.
- [ ] **User approval:** the user confirms that the full backdrop aesthetic is complete before storyboarding begins.

## 5. Story and shot list

- [ ] **Story first:** most of the story is written in [STORY.md](STORY.md) before any video is made, as the user set on 2026-11-21. The storyboard starts from the beginning of the story.
- [ ] **Script or beat outline,** split into scenes, in [STORY.md](STORY.md).
- [ ] **Each scene:**
  - its location, and day or night
  - the characters, with their outfits and hairstyles
  - only the objects needed in this story moment, and each weapon's state: for Ozzy's golden staff, retracted at his left waist, extended in his left hand, or absent; never force visibility or duplicate an asset
  - its story moment (quiet, tension or climax) from the README's reactive environment table, and the character the scene reacts to, whose accent the location takes on
  - the location's reactive state for that moment, inside and outside where the scene uses both, from the location's README entry
- [ ] **Shot list:** every shot numbered, with:
  - the characters in it
  - framing (wide, medium or close-up)
  - camera angle and lens, with its camera line from the README's Camera lines
  - which way each character faces, keeping one-sided features toward the camera where the story allows
  - each weapon's state
  - the action
  - which doors are open: a door that opens for characters, like Orion's sliding doors, is open only while someone goes through it
  - the keyframes it needs (start, key poses, end)
  - its length in seconds, with every shot together making the video's 30 seconds
- [ ] **Storyboard:** a rough 16:9 thumbnail for every shot.
- [ ] **Room to breathe:** Each video breathes. A storyboard isn't crammed with beats: its shots take their time, so the environment and the characters both have room on screen, as the user set on 2026-11-21.
- [ ] **Scenes can run past one clip:** a scene may run longer than 30 seconds. It isn't condensed to fit: what doesn't fit goes into the next storyboard and the next 30-second clip, as the user set on 2026-11-21.
- [ ] **Continuity:** checked across every scene:
  - characters stay on their side of the line of action
  - eyelines match
  - outfits, hair and objects in hand carry from shot to shot
  - weather and light stay steady through the scene

## 6. Each shot's stills

- [ ] **Background plate first, then LOCK:** generate the location from the exact shot camera with no characters in the intended reactive state, using the all-in-one block without the Characters line. After user approval, preserve the exact plate file as read-only. Each camera position has its own locked plate; never use a different view. If an approved plate already exists for the shot's location, camera position and time of day, including one made for a test video, it's used again instead of being generated, as the user set on 2026-11-21.
- [ ] **PLATE LOCK — mandatory for all keyframes:** no background regeneration, inpainting, repainting, mural/graffiti alteration, relighting, cropping, reframing or replacement. Do not ask an image generator to generate the finished full scene or “preserve” an approved plate. Generate or edit **only the character**, then **directly composite** the character over the exact approved plate. All background pixels outside the character alpha mask must remain unchanged. No shadows, effects or reflections outside that mask without a separate user-approved plate revision.
- [ ] **Verify plate integrity:** compare each finished keyframe with its assigned approved source plate **pixel-for-pixel outside the character's alpha mask**. Reject any output with even one changed pixel; fix the composite, never the locked plate. Record the plate used and the result of the comparison.
- [ ] **Lossless, at the finished size:** the locked plate and every keyframe are PNGs, and the character is composited onto the 1920×1080 plate itself. A composite made at a generator's size and then scaled changes the plate's pixels along the character's edge.
- [ ] **Shadows and reflections:** when a shot needs a character's shadow or reflection on the location, it gets a plate revision that has them, approved by the user before it's used.
- [ ] **Fix each element before compositing:** generators often put one-sided marks on the wrong side, or on the back of a hand, even when the prompt says otherwise. Check every character element against their README entry and fix it in the element, by painting the mark out with the colour around it, before it goes on the plate. Never fix it on the plate.
- [ ] **Size and depth from the plate:** scale each figure from the plate's perspective, measured from objects of known size in it, such as a 210 cm door or a bollard, so heights match the size chart. Figures standing at the same depth keep the chart's height relationship.
- [ ] **In front stays in front:** anything on the plate nearer the camera than a character, like steam rising from a vent, stays in front of them. Place the character so they don't cover it; if they must, that's a plate revision.
- [ ] **Shared cameras share a plate:** keyframes from the same camera position use the same locked plate, so nothing in the background changes between them.
- [ ] **Finished full frame (pixel-preserving composite, NOT full-scene regeneration):**
  - **Prompt:** for character generation or edits, show the user the subject, every character's exact README style block and the job's full style block, including the verbatim master style line, before sending for a new go-ahead. A character made on their own uses the README's [compositing block](README.md#compositing-block), with its light and camera filled from the plate, and something that glows and isn't a character, like the comet, uses its [glowing-element block](README.md#glowing-element-block).
  - **References:** attach canon character sheets and approved poses when supported, but do not use a previous whole-scene keyframe as the background.
  - **Plate:** load the **exact approved camera-position plate as the compositing base**, never as a soft visual reference for a generative background.
  - **Delivery:** show one finished **1920×1080, 16:9** image with the character in the unchanged background. Character-only cutouts remain internal production assets.
- [ ] **Show before generating:** every prompt shown, saved and priced in credits before it's sent. Each image's prompt, seed and settings are recorded next to it.
- [ ] **Keyframes:** each uses its **assigned locked plate**. Within the same camera position, only the character pose, expression and placement may change. For camera moves with separate views, switch to the separately approved plate for each camera position. An approved older frame with a visual exception is not permission to repeat the mistake or modify later plates.
- [ ] **Canon check on every still:**
  - [ ] **Plate lock passes:** all pixels outside the character alpha mask match the approved plate exactly for this camera position; murals, signage, buildings, lighting, weather, pavement and reflections are untouched
  - [ ] each character matches their README entry and sheets: one-sided features stay on the character's anatomical left or right as written, never mirrored to suit the frame; tattoos, implants, insignia and awards remain in their approved anatomical positions; hair, outfit, and colours match their hex codes
  - [ ] objects match their object sheets, and each weapon is in the state the shot list records
  - [ ] heights match the size chart
  - [ ] characters are in crisp near-black line art, heavier on the silhouette, with no hatching, and the environment is in thin tinted lines, never black
  - [ ] characters own the pure black, the brightest highlights and their accent colour
  - [ ] the location's main light is the characters' rim light, from the same direction in every still of the scene
  - [ ] the reactive state matches the story moment
- [ ] **Fix or redo:** a still that fails is fixed locally or regenerated, with any new prompt shown first, then checked again.
- [ ] **Save:** saved under the shot's name, together with its plate.

## 7. Ready for animation

- [ ] **Mandatory chronological re-review:** start at opening beat 1 and move forward shot by shot. Follow the [Animation and Motion Continuity Skill](.agents/skills/toonville-animation-motion/SKILL.md), verify actual source assets and adjacent shots, record motion/lighting/contact continuity and draft timed movement instructions. Existing approvals stay locked. Any necessary correction needs its own authorization.

- [ ] Every shot in the shot list has all of its keyframes.
- [ ] Every still has the same frame size: 16:9 at 1920×1080.
- [ ] Every clip runs at 1280×720 and 60 fps (1,800 frames per 30-second clip), and the cut runs 30 seconds.
- [ ] Every shot's background plate is kept next to its stills, so characters can later be separated and animated over the background.
- [ ] Neighbouring shots cut together: screen direction, eyelines, light and reactive state carry across the cut.
- [ ] A final pass through every scene in order, with each character compared side by side against their sheets.

## 8. Video generation and sound

- [ ] **Fluid movement and seamless handoffs:** apply the [Animation and Motion Continuity Skill](.agents/skills/toonville-animation-motion/SKILL.md) to every prompt, render and join. Record starting and ending physical states, timed action, weight transfer, follow-through, camera state, and actual accepted endpoint references. Build one continuous master timeline; match consecutive 30-second installments and inspect their joined playback before approval. Resolve technical specification conflicts before rendering. No interpolation can excuse bad source motion.
- [ ] **Silent render, continuous sound:** apply the [Audio Continuity Skill](.agents/skills/toonville-audio-continuity/SKILL.md). Plan approved dialogue/timing before animation, disable generated audio, preserve separate post-production stems, and check synchronized cue timing, voice identity, ambience, music, rights and uninterrupted sound across boundaries. Obtain separate approval for picture, sound and final assembly.

A storyboard is a continuity and timing map, not a substitute for the character, prop and location references. A multi-panel storyboard may communicate shot order and composition, but generate or supply separate clean references for the character, important props and approved location. Do not expect a video model to reproduce tiny panel details as exact frames.

- [ ] **Storyboard plan:** assign every shot a number, start/end action, camera movement, framing, duration and transition. For a 30-second clip, all shot durations add up to exactly 30 seconds. Use a multi-panel overview as a guide; create separate 16:9 keyframes for any shot that needs precise control.
- [ ] **Reference pack:** attach the approved character turnaround/pose, object sheet and location plate separately wherever the chosen video platform supports them. Keep the storyboard as the sequence guide. Do not assume every platform exposes the same reference slots or accepts the same number of images.
- [ ] **Video prompt:** write each shot's action and camera movement clearly, then include the relevant character style block and the README's [video block](README.md#video-block). Preserve the established master style line and the video block word for word. Do not shorten them to fit a video tool without first preparing and showing an approved short backup.
- [ ] **Keyframes as start and end frames:** each clip runs from its shot's start keyframe to its end keyframe, on a model that takes both, so it begins and ends on approved, plate-locked frames. A shot with more keyframes than the model takes is made as one clip per pair, cut together to the shot's length. A clip longer than the shot, because of the model's shortest length, is trimmed in editing.
- [ ] **Credits first:** check the tool's balance and each clip's cost before showing its prompt, so a go-ahead isn't held up by an empty account.
- [ ] **Check each clip against its frames:** a video model redraws every frame, so a clip can't pass the plate lock's pixel check. Compare its first and last frames with its keyframes, and the frames between for drift: murals, signs and lettering, one-sided marks, heights and the location.
- [ ] **Conform to 60 fps:** once a clip passes that check, interpolate it to 60 fps at 1280×720, as in the README's [Video spec](README.md#video-spec), then check the in-between frames, above all on fast moves, for smeared or doubled ink lines, morphing shapes and blurred flat colour. A clip that fails isn't used until it's fixed.
- [ ] **Generation platform:** record the actual platform, model/version, mode, reference inputs, prompt, duration, aspect ratio, resolution, frame rate, seed (if available), settings and credit cost. Platform-specific upload instructions belong in the project notes only after the platform is identified; do not assume Seedance's interface is the same across providers.
- [ ] **Shot review:** review motion, anatomy, screen direction, object state, lighting, location continuity, and start/end frame stability. Reject or repair any shot that mirrors one-sided tattoos/implants, changes the prop design, invents a new location, or breaks the approved action.
- [ ] **Sound pass:** plan dialogue, footsteps, movement, impacts, machinery, ambience and music alongside the picture. Sound must communicate essential story information even to a viewer who cannot see the screen. Keep sound cues synchronized with visible actions; do not rely on visuals alone for a critical beat.
- [ ] **Edit and conform:** assemble the approved shots to exactly 30 seconds, conform to 1280×720 at 60 fps, and check transitions, audio levels, ambience continuity and the final mix.
- [ ] **Final approval:** show the finished clip for user review. Only explicit approval makes it final canon. Record its clip ID/path, prompt and settings, approved status, and any known deviations in the project inventory.

## Crystal Tower control room — canon location milestone (2026-11-17)

- [x] **Architectural direction user-approved:** smooth, continuous constructed royal spaceship interior, not a natural cavern; Crystal Mountain rock remains outside the hull and observation glazing.
- [x] **FIRST DORMANT CONTROL-ROOM FOUR-VIEW LOCATION SHEET USER-APPROVED CANON:** user explicitly replied **"Canon"** to the rendered sheet. The visual canon includes one major panoramic wide view and supporting command console, generator architecture, and barred-entry views. Preserve the exact four images together as one complete sheet, not as newly generated independent views.
- [x] **Original preserved losslessly:** `Toonville_CrystalTower_ControlRoom_Dormant_Canon_Original_1672x941.png`, SHA-256 `df01778807e393ab5ff85f12c4b81889950a1c1cc096fe553df9253c251753e2` (exact approved generated source). Derived 16:9 production image `Toonville_CrystalTower_ControlRoom_Dormant_Canon_1920x1080.png`, SHA-256 `990e1109383f528013bbad7f07ee6221dc4303742d964e8fde235e27613a2312`, is a **resize only**, not new art. Pack `Toonville_CrystalTower_ControlRoom_CANON_Backup.zip` contains both images and SHA256/usage notes. Images have been saved in the conversation working storage; **binary GitLab backup not yet verified**.
- [x] **README canon description updated:** location, dormant state, all four views, visible white/crystal-blue/navy/gold/violet materials and lighting, barred gate, panoramic mountain-facing window; explicit boundary that unshown interfaces and engineering remain undecided.
- [ ] **Next location work:** independently establish exact room scale, walking paths and door/camera reverse angles, staff-control interface mechanism, generator engineering / power pathways and awake-state appearance. **Show each complete Toonville prompt and obtain its own go-ahead** before any new image or edit. Do not silently upgrade draft ideas or implied elements to canon.
- **Scene note:** image contains **no characters**, so five-finger anatomy, handed tattoos, implants and weapons are not visible to audit. Checked **view by view** for matching room identity, construction, materials, sealed gate and rock separation. Original unchanged; future camera-specific plates must be approved and then pixel-locked before character compositing. STORY.md does not require changes; no new plot decisions were added.

### Crystal Tower control room reverse-angle canon — 2026-11-17

- [x] **Reverse-angle prompt separately authorized:** user approved making the proposed reverse-angle environment-only image of the existing dormant control room.
- [x] **Reverse-angle output explicitly approved by user:** user then replied **"Approve"** after seeing the rendered image. The view from near the central console toward the closed barred gate is now *a separately canon-approved second camera view* of the same room; original four-panel control-room sheet remains unmodified.
- [x] **Source preservation and production resize:** generated `crystal_tower_s_sealed_gate.png`, copied byte-identically to `toonville_control_room_canon/Toonville_CrystalTower_ControlRoom_ReverseAngle_Canon_Original_1672x941.png` (1672×941, SHA-256 `32df849618b0e6e2d94051400d466e806779525e7647e822320260f380837057`); `toonville_control_room_canon/Toonville_CrystalTower_ControlRoom_ReverseAngle_Canon_1920x1080.png` is a Lanczos resize only (SHA-256 `744c1a73110632a3244c4213053d6b7ca5eaee6c5197894b0a32705fcbc13a2`). Unaltered master original first sheet remains unchanged.
- [x] **View QC:** same cloud-white and navy enclosing arches, violet/cobalt glow, royal-gold ribs and floor lines, suspended ice-blue faceted crystal, symmetrical ringed crystal generator towers, recessed seating, and closed gate; no mountain rock within the hull, and no characters or weapons. No anatomy, handed tattoo or insignia applies. Close-up device engineering, interface mechanism and active-state visuals remain undecided.
- [x] **Backup and GitLab canon text:** files packaged in `Toonville_CrystalTower_ControlRoom_ReverseAngle_CANON_Backup.zip` (SHA-256 `49e4c165ac7306480a6c7a019e0008d946ee9b01708e18b0bb0beba39eee9a8f`), with comparison/QC; README and `locations/crystal-tower/control-room/CANON.md` updated. **Binary GitLab backups not yet confirmed; do not imply that the actual PNGs have been committed.**
- [ ] **Next:** begin exact interior spatial/scale continuity and control-station/staff mechanism *separately*; any new image or edit requires the full README-mandated prompt shown first and another explicit approval.

### Crystal Tower floor-plan first-generation QC history and subsequent canon approval — 2026-11-17

- [x] User approved the specific full top-down control-room floor-plan generation prompt (existing panoramic window and command at top, sealed gate at bottom, paired generators and seating, smooth manufactured ship walls).
- [x] Generated and saved one 1672×941 original image: `Toonville_ControlRoom_OverheadFloorPlan_DRAFT_Original_1672x941.png` SHA-256 `9cacfbf5902ca408b0cf25be54f348d524a9592b2eb14f15265d1a88ad19cab3`. Created 1920×1080 no-crop review resize `Toonville_ControlRoom_OverheadFloorPlan_DRAFT_1920x1080.png` SHA-256 `039edabfcdf53d35305b98a7c95ee42645d840062bb338cbba38d37f0c989ba3`. Review archive `Toonville_ControlRoom_FloorPlan_DRAFT_Review.zip` with QC JSON.
- [x] QC: visual palette, command/window/gate arrangement, paired seating and generator towers generally correspond to approved main/reverse views. No characters; no anatomy or handedness visible. Style largely consistent with cel-shaded environment.
- [x] **QC concerns accepted by user in subsequent canon approval:** the image is high oblique, not strictly orthographic, and extra side-wall doorway-like shapes are visible. Initially flagged for rejection; user subsequently said **"Canon"** with these findings disclosed. The original draft QC record remains as historical documentation. This is now an **approved visual location sheet** but NOT a measured 2D engineering floor plan. No additional room access behavior or hallway destinations are thereby established.
- [x] **Approval gate completed:** user explicitly approved the existing generated image as canon after the QC findings were shown. Copy unchanged to canon naming and retain the two earlier control-room canon images. Any later revision/generation still requires a new full prompt and separate authorization. No video production or staff-interface mechanics were authorized by this approval.

### Crystal Tower control room — floor-layout image officially canon (2026-11-17)

- [x] **Result individually accepted as shown:** after receiving the generated oblique floorplan and QC exception summary, user explicitly said **"Canon"**. This overrides the prior "not canon" status for the **same unmodified image**. Image canon does not convert the camera to true perpendicular orthographic or establish exact scale.
- [x] **Preserve approved binary unchanged:** `toonville_control_room_canon/Toonville_CrystalTower_ControlRoom_FloorPlan_Canon_Original_1672x941.png` (SHA-256 `9cacfbf5902ca408b0cf25be54f348d524a9592b2eb14f15265d1a88ad19cab3`); `toonville_control_room_canon/Toonville_CrystalTower_ControlRoom_FloorPlan_Canon_1920x1080.png` (Lanczos resize only, SHA-256 `039edabfcdf53d35305b98a7c95ee42645d840062bb338cbba38d37f0c989ba3`). The files are byte-identical to the previous review images under new CANON filenames; no edits. Backup ZIP `Toonville_CrystalTower_ControlRoom_FloorPlan_CANON_Backup.zip` SHA-256 `89780cc6e62fd6670c6ee52395a2154bb324e2c897ef3b74cfadcca9f974b587` also includes exception-aware notes and integrity hashes.
- [x] **Visual continuity QC:** existing mountain-facing panoramic window, raised three violet-display command station, paired curved seating, sweeping navy/gold/violet inlay floor, twin blue-crystal ringed generator structures, sealed gate; manufactured white/navy/gold hull; no figures, weapons or lettering.
- [x] **Accepted exceptions:** a high oblique aerial view, *not* a strict top-down drawing; visible side wall doorway-like shapes/niches, *not* approval for extra routes or room functions. Exact dimensions, character blocking, controls, activation logic and any rooms beyond remain open. Do not reinterpret the side openings without specific user approval.
- [x] **GitLab canon record:** update `README.md` location and `locations/crystal-tower/control-room/CANON.md`; previous four-panel and reverse-angle canon assets untouched. PNG binaries remain conversation assets and are not confirmed GitLab repository backups.
- [ ] **Next design item:** establish usable scale and path placement with an independently approved plan (or annotate the approved art without altering its canonical master, after separate user go-ahead). No auto-generation, retouching, or retroactive visual corrections.

### Crystal Tower control-room scale study 01 — approved operation, failed character-only result (2026-11-17)

- [x] User explicitly approved the full proposed high-oblique **isolated Ozzy** (`CHAR_001`, `SKIN_001` balaclava outfit without staff) character-element scale study: neutral standing pose, camera toward command console, exact `#808080` mid-grey backing; plate compositing intended only after separately reviewed clean character source.
- [x] A generated output was received but **rejected from canon on visual continuity QC**: it regenerated the entire Crystal Tower control room instead of producing isolated Ozzy, and Ozzy faces camera rather than mountain-facing command station. This is not a legal 1920×1080 composite over the immutable canon plate. Cannot establish any precise or apparent room height scale. Hand digits, left web tattoo, inner-left-wrist chip and anatomical-left balaclava flag cannot be examined at this figure size.
- [x] Preserved original rejected `Toonville_ControlRoom_ScaleStudy01_REJECTED_DRAFT_Original_1672x941.png` (SHA-256 `ddff800e1c0d01a8552de09bf00b27af8c0e4b906c79c4db43fca1800ef4af30`) and two-view comparison JPEG (SHA-256 `48bc1c9e76eb2e74c67e3e1de51d20ea5b64f8e944f14980a92d22f98024e432`); QC manifest and images packaged in `Toonville_ControlRoom_ScaleStudy01_REJECTED_REVIEW.zip` (SHA-256 `bd93ead33078a2408eae8ca994b4e18bf1ebd4f79b891a119cfddaec7b1e7d0d`). Image binaries are conversation downloads, not GitLab-backed.
- [ ] **No new action approved** after failed output. Before any new generation show the *full* exact README-mandated character style block + compositing job block and await a **separate explicit authorization**. Generate only a character on flat grey; inspect character orientation, height proportions and handed anatomy *before* non-generative placement. All three approved control-room images remain independently immutable. No floor measurements, new walking paths or Ozzy placement become canon from this test.

### Crystal Tower control-room isolated Ozzy scale study 01 — corrected-generation attempt (2026-11-17)

- [x] User approved the corrected complete Toonville `CHAR_001` / `SKIN_001` masked-without-staff character-only scale study prompt. It specified a high-oblique rear-facing view with exact mid grey `#808080`, no scene generation and no compositing yet.
- [x] Received isolated figure image `Toonville_ControlRoom_ScaleStudy01_Corrected_REJECTED_Original_1672x941.png`, original 1672×941 PNG, SHA-256 `9b2757bbbb019e25cab09c853381b1cb6b3464486faf4df6cfd09ff7c30d8da9`; matched rear-facing camera and no background environment. Saved unchanged with QC manifest in `Toonville_ControlRoom_ScaleStudy01_Corrected_REJECTED_Review.zip`, SHA-256 `faadecd14dce8f149c6bad9b177037e002e1af9cdf00520263a4644a2ce9c2ca`.
- [ ] **QC FAIL — do not use or canonize:** `$` erroneously shown on the BACK of the anatomical LEFT hand instead of the left thumb-index WEB; background samples not exact uniform `#808080`; mask lettering is not reliable and five-finger anatomy cannot be fully confirmed. Inner left wrist chip is hidden, not proof of correct placement. No source/canon room image changed, no floorplan composite created.
- [ ] **NEXT APPROVAL GATE:** decide on a new precise isolated-character image edit (tattoo removal/reposition, grey normalization) or fully new generator retry; show its complete README-compliant Toonville prompt and obtain **new explicit approval** for each send. Keep all prior canon location images immutable; do not infer architectural height from rejected art.

### Crystal Tower scale study 01 precision edit — correction made, result awaiting review (2026-11-17)

- [x] User approved hand-tattoo/background-only correction prompt for prior rejected isolated Ozzy rear-view source (original SHA-256 `9b2757bbbb019e25cab09c853381b1cb6b3464486faf4df6cfd09ff7c30d8da9`). **Approval applies to editing the draft, not canonization or compositing.**
- [x] Generated edit candidate still left marks on back of LEFT hand; not accepted. Used original isolated source and conservative local non-generative hand inpainting instead; exact `#808080` background normalized by silhouette mask, no new figure or room generation.
- [x] Produced original-size `toonville_control_room_scale_review/precision_correction/Toonville_ControlRoom_ScaleStudy01_PrecisionCorrected_REVIEW_Original_1672x941.png` SHA-256 `a7f6ae5fa8d5dfdd1f94eed8654109e659bf759c7ab8d91359348a535d4810e0` and 1920×1080 `Toonville_ControlRoom_ScaleStudy01_PrecisionCorrected_REVIEW_1920x1080.png` SHA-256 `d300b7b5085df946c53f1108fec2250791427b41caa31cbd2d4b5a82b058e366`. QA: 1,381,653 original-size fully outside pixels are exact RGB 128/128/128; 0 deep-foreground pixels changed outside the localized skin patch + silhouette border.
- [x] `Toonville_ControlRoom_ScaleStudy01_PrecisionCorrection_REVIEW_Pack.zip` SHA-256 `d500dc905c41d5fdaae2766d56e036b70aa4203ad7fad37d7578653b43c40e6d` includes original-size and video-size review images, before/after hand crop, QC JSON, reproducible local processing code. Files exist as conversation downloads; not GitLab binary backups.
- [ ] **IMAGE RESULT NOT YET USER-APPROVED / NOT CANON.** Incorrect dorsal `$` appears removed and left-hand web remains unmarked because concealed; however five fingers per hand, individual mask lettering, white New Era flag and inner-left-wrist chip cannot be verified from the rear view. Do not certify absent markings or infer other new canon. No new character pose or room scale approved.
- [ ] **Next gate:** user separately reviews/approves this corrected isolated image. If accepted, show a **new complete plate-compositing prompt and secure another explicit approval** before scaling/placing figure on the **copied, exact locked floor-plan image**; all pixels outside matte must remain plate-identical. All three approved room images remain immutable.

### Crystal Tower control-room Scale Study 01 — Ozzy isolated reference individually approved (2026-11-17)

- [x] User explicitly **APPROVED the previously reviewed precision-corrected isolated Ozzy** as an input to the proposed control-room scale test. The user did **not** authorize the actual room composite or agree to any measured scale/position or global character redesign.
- [x] Saved unchanged duplicate originals of the already-reviewed PNGs: `toonville_control_room_scale_canon/Toonville_ControlRoom_Ozzy_ScaleElement_APPROVED_Original_1672x941.png` SHA-256 `a7f6ae5fa8d5dfdd1f94eed8654109e659bf759c7ab8d91359348a535d4810e0` and `toonville_control_room_scale_canon/Toonville_ControlRoom_Ozzy_ScaleElement_APPROVED_1920x1080.png` SHA-256 `d300b7b5085df946c53f1108fec2250791427b41caa31cbd2d4b5a82b058e366`. Backup `Toonville_ControlRoom_Ozzy_ScaleElement_APPROVED_ReferencePack.zip` SHA-256 `4fac83bc316850d5a4b43c929c6284688860eae3aac4bdfcf66a14b6ad2f572e` with approvals/limitations README and hash manifest. These are conversation files, **not GitLab binary uploads**.
- [x] Anatomical record retained: wrong dorsal `$` tattoo removed; correct anatomical left web obscured; hand finger count, balaclava wording/left flag and inside left wrist chip still cannot be fully confirmed from isolated pose at this angle. The approval for scale use does **not** waive these requirements.
- [ ] **Next gate: non-generative scale-test composite**, not yet authorized: show complete master style and Ozzy character block/README compositing block before any processing; user approves independent placement of approved isolated element over a **COPY** of the exact canon oblique room reference. Every background pixel outside character alpha mask must remain byte-identical to canonical floor-layout PNG. Establish only provisional scene occupancy/scale relative to image, no absolute room measurements absent a grounded architectural dimension; display for new result approval. No new rendering, retiming, weapons, physics or lore.

### Crystal Tower — Ozzy isolated scale-study element explicitly approved (2026-11-17)

- [x] User said **"Approved"** after review of precisely corrected isolated character element `Toonville_ControlRoom_ScaleStudy01_PrecisionCorrected_REVIEW_1920x1080.png` (SHA-256 `d300b7b5085df946c53f1108fec2250791427b41caa31cbd2d4b5a82b058e366`). Approval is scoped to this **isolated reference for the Crystal Tower room scale test only**; it does not establish a reusable new character pose as canon for other shots, or an approved placement, calibrated room measurements, or a completed full-frame composite.
- [x] Saved unmodified copies: `toonville_control_room_scale_canon/Toonville_ControlRoom_Ozzy_ScaleElement_APPROVED_Original_1672x941.png` (SHA-256 `a7f6ae5fa8d5dfdd1f94eed8654109e659bf759c7ab8d91359348a535d4810e0`) and `toonville_control_room_scale_canon/Toonville_ControlRoom_Ozzy_ScaleElement_APPROVED_1920x1080.png` (SHA-256 `d300b7b5085df946c53f1108fec2250791427b41caa31cbd2d4b5a82b058e366`); backup `Toonville_ControlRoom_Ozzy_ScaleElement_APPROVED_ReferencePack.zip` downloadable in the chat, GitLab PNG binary backup **not verified**.
- [ ] **Next approval gate:** present one full non-generative scale-study composite plan, using approved 1920×1080 character and the approved 1920×1080 **oblique floor-layout** plate, clear alpha-matting with no alteration outside character mask, and provisional position near closed gate facing raised command station. Seek user approval of the specific placement/compositing plan before producing anything. No calibrated room scale can be inferred solely from a rendered gate without established gate dimensions. The 3 individually approved room background masters remain immutable.

### Crystal Tower control-room Ozzy Scale Study 01 — finished image USER-APPROVED CANON (2026-11-17)

- [x] User explicitly authorized the **separately shown non-generative composite operation** (`"Approve composite 01"`), using the approved isolated rear-view `CHAR_001`/masked `SKIN_001` no-staff element and approved oblique 1920×1080 floor-layout camera plate. **This is authorization to produce/review the composite, not approval of resulting image as canon.**
- [x] Recovered the exact approved PNG input bytes from original generation source + documented pixel-correction/resampling procedure; **source hashes verified**: plate `039edabfcdf53d35305b98a7c95ee42645d840062bb338cbba38d37f0c989ba3`, approved character `d300b7b5085df946c53f1108fec2250791427b41caa31cbd2d4b5a82b058e366`. No other angle, reference or rejected character source substituted.
- [x] Produced `toonville_control_room_scale_composite01/Toonville_CrystalTower_Ozzy_ScaleStudy01_Composite_REVIEW_1920x1080.png` (SHA-256 `bfcba1155369cfc51897a40b9361a158f312e29aa7e57d9a6a1b752795eb0259`) by non-generative cutout/alpha composite at native locked 1920×1080 size. Ozzy placed provisionally near closed gate facing three-display station, nominal feet at (960,800), silhouette height 210px (top-left 922,590, width 76px). No added environment effects or source modifications.
- [x] **Mandatory plate-lock QC PASS:** per-pixel comparison confirms **zero changed pixels outside sprite's actual alpha mask**; 11,039 inside-mask output pixels changed. Saved full-size alpha matte and machine-readable audit. Backup `Toonville_CrystalTower_Ozzy_ScaleStudy01_Composite_REVIEW_Backup.zip` SHA-256 `31bbd058892f33f2fe9a295b8978e808d7d2392fa0210634f73069fbd70b4688` contains result, matte, QC and approved input PNGs, for download in this conversation; GitLab binary copy not verified.
- [x] **FINAL REVIEW APPROVED / CANON (2026-11-17):** user explicitly replied **"Canon"** to the finished Composite 01 frame, after seeing the full-resolution image and background pixel-lock check. Preserved that **exact same PNG without regeneration or modification** as `toonville_control_room_scale_canon/Composite01/Toonville_CrystalTower_Ozzy_ScaleStudy01_Composite_CANON_1920x1080.png` SHA-256 `bfcba1155369cfc51897a40b9361a158f312e29aa7e57d9a6a1b752795eb0259`. Visual placement at feet (960,800), 210px figure height in this image is now canon **for this scale-study shot only**. **Physical scale remains TBD** (no real-world doorway dimensions/calibration), and unobservable anatomy/lettering remains subject to written canon. All three independently canonized room plates unchanged. Final portable archive `Toonville_CrystalTower_Ozzy_ScaleStudy01_CANON_Backup.zip` SHA-256 `f5de6da5da4aef1066a39eb4b42293422d7fdb9b4d235f9f76a3939963cc4a16` includes the byte-exact finished image, matte, original input plate and character, and manifest. **GitLab PNG binaries not yet backed up; user should save the downloadable backup ZIP.**

### Crystal Tower Scale Study 04 — corrected reference final result USER-APPROVED CANON (2026-11-17)

- [x] User expressly authorized the separate correction via **"Approve correction 04"** after reviewing the full correction prompt. This authorization does **not** rescind or edit the previously accepted Scale Study 04 image and does **not** confer canon status on the new worksheet.
- [x] Prepared 1920×1080 `Toonville_CrystalTower_ScaleStudy04_CORRECTED_REVIEW_1920x1080.png` SHA-256 `44a8b291a051774e45db963b9030944010a2aa8d5466cf370d60f61563359a74`, using a non-generative cutout of existing front-view character artwork plus technical vector dimension labels on grey `#808080`. Gate envelope **10ft high ×6ft wide = 480×288px**, Ozzy **300px shod** (296px barefoot reference), common ground baseline y=785px; physical ratio **62.5%** verified. Gate frame/bars/arch/mechanism not invented.
- [x] **Source provenance limitation:** Original GitLab JPEG `characters/ozzy/ozzy-main-outfit-jacket-balaclava-no-staff.jpg` recorded SHA-256 `a720e1cac3f085f956bda040a33a1834052c0b4152e7c5c166574c1e176b0326` and size 5504×3072 was confirmed by GitLab but **not downloaded as bytes**; instead used the locally available user-provided 1536×857 `MaskedNW.jpeg` SHA-256 `9a30a48c6f0bc65ffac0f872815d30093421a4681a11cb9f14ea0314be410943` that visually matches the same approved turnaround. Do **not** assert binary identity with original GitLab master; it is a reduced-resolution copy.
- [x] Wrong dorsal dollar sign on **Ozzy's anatomical LEFT hand** locally removed from the isolated **worksheet-only** copy. Correct left thumb–index web detail not newly fabricated because too small/obscured. Small fingers, inner-left wrist chip and balaclava flag remain unverified from reduced front image. No staff or new pose. Original character copy and previously canonized full-frame Scale Study 04 PNG SHA-256 `166d2bb71c136c24239a8c011a18539c5c691cc0e11c07fdc51eb3f30ed4c65c` still byte-identical.
- [x] Downloadable archive `Toonville_CrystalTower_ScaleStudy04_CORRECTED_REVIEW_Backup.zip` SHA-256 `10f1495b3de572eea42c841219f81c813b86106a7466a8f92f70660c4814405d` contains corrected image, technical/anatomical report, JSON/matte, local source and original canon art with reproduction script. GitLab retains metadata; PNG backups are not confirmed stored there.
- [x] **USER FINAL APPROVAL — CANON:** after the earlier `"Approve correction 04"` authorization and completed corrected worksheet, user explicitly replied **"Canon"**. Record the exact existing `Toonville_CrystalTower_ScaleStudy04_CORRECTED_REVIEW_1920x1080.png` at SHA-256 `44a8b291a051774e45db963b9030944010a2aa8d5466cf370d60f61563359a74` as the approved corrected technical sheet. It is an **additional** canon Scale Study 04 reference at 1920×1080 with 480×288px gate and 300px Ozzy, **not a replacement for** the separately canonized original 1672×941 image. The old `_REVIEW` filename and backup ZIP remain historical filenames; do not imply a byte-identical `CANON`-renamed PNG exists. Source provenance and unresolved fine anatomy limits described above remain binding. No binaries were available locally for a new checksum check or replacement backup in this session. Future art changes require a fresh full prompt and go-ahead; original sheets and room plates remain untouched.

### Crystal Tower Scale Study 04 — final image user-approved canon, with continuity exceptions (2026-11-17)

- [x] User explicitly replied **"Canon"** to the **completed** front-elevation technical diagram. Archival canon scope is this **exact image**, not a new uniform pixel scale, gate-mechanism design, Ozzy hand-tattoo position, or global character reference.
- [x] **Unmodified, byte-verified approved image:** `Toonville_CrystalTower_ScaleStudy04_FrontElevation_CANON_Original_1672x941.png`, 1672×941, SHA-256 `166d2bb71c136c24239a8c011a18539c5c691cc0e11c07fdc51eb3f30ed4c65c`. The original user-visible render was not edited or resized. Final ZIP `Toonville_CrystalTower_ScaleStudy04_CANON_Backup.zip` SHA-256 `ac8f35cbfb42e5c9a0e494341286d38c51426eece6472bf0878a4b36077ca21b` contains exact PNG, QC manifest and explanatory README. User should save the download; binary upload into GitLab is not confirmed.
- [x] **Explicitly documented deviations:** full-scene image was generated instead of pixel-extracting the existing Ozzy front-view (the approved plan called for non-generative compositing), and actual output is 1672×941 instead of 1920×1080. The figure in the generated illustration is **almost as tall in screen pixels as the gate marker**, contrary to 10ft gate vs shod Ozzy ~190.5cm physical ratio **62.5%**. The generated left-hand dollar tattoo is drawn dorsally, **not on the canonical anatomical LEFT thumb/index web**. Small flags and lettering/fingers not fully verifiable. The image also retains the embedded pre-approval 'TECHNICAL REVIEW — NOT CANON' lettering. Each error stays an **asset-specific exception only**, never a change to source-of-truth design, dimensions or future placement.
- [x] Confirmed physical canon separately: gate 10ft high × 6ft wide; Ozzy 6ft2in barefoot and ~190.5cm shod. Gate box and dimensions may be used as written **numerical anchors**, but this particular illustrated juxtaposition **must not be used** to measure actual pixel scale.
- [ ] **Next independent approval, if needed:** prepare a new non-generative and dimensionally accurate Scale Study 04-CORRECTED **separate file**, beginning with the exact canonical character source, maintaining anatomical left-web tattoo and real shod figure/gate 62.5% proportion. Show the complete prompt before any generation, editing or recompositing. Do not silently repair the user-approved original. Existing room plates and earlier character art stay locked; Study 03 remains review-only.

### Crystal Tower control-room sealed gate — width confirmed, both dimensions now canon (2026-11-17)

- [x] User replied **"Six feet wide"** to the explicit outstanding question of the sealed gate's width. The existing dark barred gate is now **10ft tall × 6ft wide**. This fixes only the gate panel/barrier's bounding dimensions; the white/navy arch, wall opening, gate bar spacing, frame thickness, mechanical operation and room dimensions remain TBD.
- [x] This user decision adds a **canon measurement**, not an authorization to redraw an image, retroactively alter the already canon Scale Study 01, or make technical Scale Study 03 canon. The existing three approved room plates, Ozzy placement and previous technical review images are untouched.
- [ ] **Next approval gate:** prepare and show a complete non-generative 10ft×6ft front-elevation/dimension study, reusing approved art only where exact reference permits, with no invented side mechanical construction or changed source plates. Secure fresh user approval before producing an image. Any scale comparison to Ozzy must retain his 6ft2in barefoot height and distinguish dimensions from oblique screen pixels.

### Crystal Tower control-room sealed gate — real-world height confirmed (2026-11-17)

- [x] **Canon physical measurement approved:** user replied **"10 ft."** when asked how tall the control room's existing sealed entrance gate should be. Record **gate panel/barred entry height = 10 feet, vertically from floor-level base to top**. Applies to the sealed vertical gate shown in the already approved reverse angle and oblique floor-layout; do **not** equate the gate height with surrounding arch height, room ceiling, or other doors. Gate width and all other architectural dimensions remain **TBD**.
- [x] **No art modifications:** The user provided a dimensional fact, not authorization to revise/resize/regenerate any existing canon source image. The three approved room images and approved Ozzy Scale Study 01 composite remain byte-unchanged.
- [ ] **Next production step requires separate approval:** prepare a depth-aware scale-calibration plan comparing Ozzy's 6'2" canon body with a 10ft gate in the oblique view. The previously approved 210px figure at nominal feet (960,800) remains canon *as depicted*, not retroactively converted into a physically calibrated measurement. If the proposed comparison or correction requires any new image, edit or overlay, show complete relevant instructions first and obtain explicit go-ahead.

### Crystal Tower Scale Calibration 02 — completed technical comparison / not canon artwork (2026-11-17)

- [x] User explicitly approved the **non-generative** scale-comparison worksheet based on the already user-approved Scale Study 01 composite and established 10ft closed barred gate. This is permission to **measure and document**, not to regenerate, resize or amend any canon art.
- [x] Source validation: approved composite SHA-256 `bfcba1155369cfc51897a40b9361a158f312e29aa7e57d9a6a1b752795eb0259`; locked oblique floor-layout plate SHA-256 `039edabfcdf53d35305b98a7c95ee42645d840062bb338cbba38d37f0c989ba3`. Canon matte still produces **zero changed pixels outside Ozzy**; original sources are untouched.
- [x] Dimensions known: gate height 10ft = 120in = 304.8cm; Ozzy barefoot 6'2" = 74in = 187.96cm; with sneakers approximately 190.5cm. Physical same-depth ratios = **61.7% barefoot, 62.5% with shoes**.
- [x] Image-only observations: Ozzy silhouette 210px (bbox x922–997, y590–799, nominal feet x960 y800); gate centre visible span approximately 160px ±20px from visually judged endpoints near x960, y870–1030. Because gate is foreground and physically taller yet appears smaller on screen, flag a **visual scale concern**. The illustrated gate has an arched top and the camera is oblique without known perspective/calibration; therefore **ASSESSMENT: INCONCLUSIVE, not a certified 3D dimensional error or corrected pixel size**.
- [x] Technical review artwork `Toonville_CrystalTower_ScaleCalibration02_WORKSHEET_REVIEW_1920x1080.png` SHA-256 `003a6b7803f134f50eb11e13c9342984f2645ffc8ae929a62d4881385418eb66`; written assessment and measurement JSON saved alongside it, with downloadable `Toonville_CrystalTower_ScaleCalibration02_REVIEW_Backup.zip` SHA-256 `0df42e67981dec4de79f7226af9fb7890e4561bf8e9eb9f92ea14780915da184`. No PNG binaries were confirmed in GitLab; downloadable conversation outputs require separate backup.
- [ ] **Next decision:** user may approve the measurement study as reference or authorize a separate **side elevation with both objects on one ground plane / validated camera projection**. Existing three canon control-room plates and finished Scale Study 01 composite remain byte-locked. **No new geometry, rescaled Ozzy image, altered gate or working access path is authorized.**

### Crystal Tower Scale Study 03 — side-elevation review sheet complete, awaiting final approval (2026-11-17)

- [x] User explicitly approved creating a **non-generative true side-elevation height reference** for `CHAR_001` / masked main outfit without staff, using an existing approved side-view turnaround, a gate-height-only ruler (fallback where actual gate side geometry not defined), and a common ground line; **not an approval of the future finished worksheet as canon**.
- [x] Verified input artwork unchanged: user-approved `characters/ozzy/ozzy-main-outfit-jacket-balaclava-no-staff.jpg` 5504×3072 SHA-256 `a720e1cac3f085f956bda040a33a1834052c0b4152e7c5c166574c1e176b0326`; locked oblique room floor-layout inset SHA-256 `039edabfcdf53d35305b98a7c95ee42645d840062bb338cbba38d37f0c989ba3`, shown reduced as **not to scale**. Source turnaround left untouched; an erroneous dorsal-hand dollar-sign mark was locally painted out **on the extracted worksheet-copy only**, and correct hidden LEFT thumb–index web was not fabricated.
- [x] Technical heights on common baseline y=755px: gate 10ft (304.8cm) = 480px marker; Ozzy in sneakers ~190.5cm = 300px side-view figure; barefoot 6'2" (187.96cm) approximately 296px. Shod-to-gate ratio 62.5%, barefoot ratio approximately 61.7%; no perspective used for either measurement. Gate width/side construction intentionally **not invented**.
- [x] Created one full 1920×1080 PNG worksheet `toonville_control_room_scale_study03/Toonville_CrystalTower_ScaleStudy03_SideElevation_REVIEW_1920x1080.png` SHA-256 `db2331d1708c0d76dec01c6ccfec3018fcee7182106c60444f1785d64359df79`, side-view extract and 300px character reference, QC JSON and assessment. Packaged with both approved source inputs and rebuild recipe in `Toonville_CrystalTower_ScaleStudy03_SideElevation_REVIEW_Backup.zip` SHA-256 `d47c124b1812d8e363d0b5fbf47b3c92d862bb279e326d7c8c91c373ff9e6151`. All source masters and 3 approved room views remain unchanged; files are conversation downloads, not confirmed GitLab binaries.
- [ ] **AWAIT USER RESULT APPROVAL:** side-elevation is a review-only technical sheet, not new character or room visual canon. Any new precise architectural dimension, gate-side design, character redrawing or replacement of the already canon oblique Scale Study 01 requires a separate prompt and explicit approval. Do not infer unestablished room scale from this reference alone.

## Current production checkpoint — 2026-11-16, updated 2026-11-21

| Production asset | Status |
| --- | --- |
| C01 Orion loading-bay control-box close-up background plate | **User-approved canon 2026-11-16 as generated**, including a **round caged amber light fixture** that differs from previously approved wide bay plates. Exact original 1672×941 retained; separate resized 1920×1080 plate prepared and locked for C01 character compositing. **Camera-specific exception** only; earlier wide plates unchanged. Conversation files: `Toonville_C01_ControlPanel_Canon_Original.png` and `Toonville_C01_ControlPanel_Canon_1920x1080.png`; still need GitLab backup. Ozzy's reaching pose and K01 composite are separately approved; K02 corrected element/composite, animation and audio remain pending. |
| C01 Ozzy reaching-right-hand character element | **User-approved 2026-11-16**, source `ozzy_reaching_for_the_switch.png`; 1672×941. Right bare hand extended toward camera-left; masked main outfit with no staff; left tattoo and governor chip hidden, never moved. Approval is for the single pose/source image, not a redesign of character canon. Source image remains in conversation assets, pending GitLab backup. |
| C01 K01 first composited keyframe | **User-approved CANON 2026-11-16**, `Toonville_C01_K01_Canon_1920x1080.png` (1920×1080, SHA-256 `63a479e51fe9bb357781083356ecfb4b7e558f089417472220c6fd7710b0bc5d`); original draft remains unchanged and identical in content. Right fingertip reaches the existing orange-lit control switch. **Plate lock passed: zero changes outside character alpha mask.** Exact keyframe now locked; **C01 K02, animation and audio not approved**. Binary is backed up as a conversation file, **not yet uploaded to GitLab**. |
| Current style & video format | **The master style is the shonen anime line**, adopted by the user on 2026-11-23 in place of the 90s-cel-anime line with `grit-shaded line intensity` (from user reference `--sref 10`); finished video target **30 seconds, 720p (1280×720), 16:9, 60 fps** (1,800 frames), as the user set on 2026-11-16; stills and keyframes stay at 1920×1080. Do not revert to older 24/30-fps values; earlier finished assets stay untouched. |
| C01 K02 first generated whole-scene attempt | **Rejected, not canon:** `a_detailed_sharp_high_contrast_90s_style_cel_ani.png` enlarged Ozzy and regenerated the locked electrical-cabinet/shutter environment. Do not use it as a source plate or approved K02 composite. |
| C01 K02 correction character element | **Individually user-approved character pose**, `ozzy_s_precise_pointing_gesture.png` (1672×941, SHA-256 `2591dd247d6c1da709ddf48a9adeadd4ac845ec2b20896c878ed4bb20e31cb9e`). Anatomical RIGHT bare index finger extended toward camera-left; LEFT hand tattoo and governor chip hidden. This approval does **not** approve any full keyframe, motion or sound. |
| C01 K02 plate-locked composite — approved CANON | **User-approved as generated 2026-11-16**, locked `Toonville_C01_K02_Canon_1920x1080.png` (1920×1080), byte-for-byte identical to prior `Toonville_C01_K02_Composite_Draft_1920x1080.png`; SHA-256 `8020467116aabc9f123ec06c15559a3d7d913e579636b650838814ab64e15e6d`. Non-generative character-only composite onto exact C01 locked background at K01's registered scale. **Plate check passed: zero modified pixels outside K02 character alpha mask.** User accepted the fingertip beside/partly on the lower rocker without a clearly depressed switch. **Lock K02 pixels; K01 and all earlier approved plates unchanged. Animation/audio and C02+ still await separate approval.** Binary remains conversation asset, not yet GitLab-backed up. |
| C01 animation prompt, K01 → K02 | **User approved the complete prompt 2026-11-16**. Seedance 2.5, locked K01/K02 reference images, generated 4 seconds and edited to 3 seconds; static camera, minimal right-hand finger motion, no model-generated audio. **Prompt approved only — no animated output or audio canon yet; current Higgsfield price/balance not verified.** |
| B01 empty wide Orion-alley background plate | **User-approved CANON 2026-11-16 as generated**. Original `Toonville_B01_Alley_Plate_Canon_Original.png` (1672×941, SHA-256 `15a9a218cc6ec62a6b9a4903fbaf8222d64ee6c82dceac20ad623afd5cd9332b`), from generated `neon_orion_alley_with_toriyama_mural.png`; locked 1920×1080 production copy `Toonville_B01_Alley_Plate_Canon_1920x1080.png` (SHA-256 `f28669d6bce79e8ace1c8bdb03afd400c1c40802cb278dc47808f7ba1df031f8`). **Separate camera-specific plate only**, not a replacement of the source video's last frame, other alley plates, memorial rules or the C01 close-up; slight new-drawing differences were accepted for B01 alone. Background **must remain unchanged outside character alpha mask**. B01 Ozzy character pose and B01 K02 full keyframe have since received their own separate approvals. The B01 plate remains immutable; bridge animation and audio are not yet approved. Files are still conversation assets, pending GitLab binary backup. |
| B01 K02 isolated Ozzy turning pose | **User-approved as depicted, 2026-11-16, with explicit acceptance following warned pose/framing changes:** `Toonville_B01_K02_Ozzy_Pose_Canon.png` (identical to `a_crisp_detailed_cel_shaded_anime_comic_illustrat.png`, 1024×1536 PNG; SHA-256 `45648bf4f5dcc876f75c8b0bb7174d11ebde59e673ec045ba9457fd74ba73d30`). Source image has Ozzy's unmarked right hand reaching camera-right, and no wrongly visible left-hand dollar tattoo or outer-wrist chip. Earlier `ozzy_reaches_for_the_switch.png` remains rejected for those placement errors. New source has **different pose, framing and portrait ratio** than the rejected first draft; these deviations are accepted **for this separate character element only**, not global canon. Non-generatively cut out and align the character onto the locked B01 wide plate; **do not change any background pixels outside the alpha matte**. The separate B01 K02 composite is now canon-approved; animation/audio **still pending separate approval**. Image still in conversation storage, not verified in GitLab. |
| B01 K01 approaching/walking isolated Ozzy pose | **User-approved the figure's WALKING POSE/FRAMING on 2026-11-16 but artwork NOT accepted for production because of known placement errors.** Original `ozzy_s_forward_stride_in_grey.png`, 1672×941 PNG, SHA-256 `afacbbd587ec69f24a42170e977b63397a826d074919f725022e9889fd245757`: `$` tattoo incorrectly drawn on BACK of anatomical LEFT hand; governor chip incorrectly on OUTSIDE of anatomical LEFT wrist. No other features are automatically changed by pose approval. **Before compositing**, use a separately approved character-only correction to remove mispositioned marks, keeping exact pose, grey isolation background, scale and outfit; then submit corrected character image for individual review. B01 plate and B01 K02 canon remain LOCKED. The original incorrect B01 K01 drawing remains rejected, while its corrected replacement and completed B01 K01 composite are now separately approved; bridge animation remains unapproved. |
| B01 K01 corrected isolated walking character pose | **User-approved canon character element 2026-11-16**: `ozzy_s_clean_handed_stride.png` (1672×941 PNG; SHA-256 `bbe7e5f7f91670a4fdb1976b27ec2ad6742cb50153669e308569001b9768644c`). The previously misplaced `$`` back-of-LEFT-hand tattoo and outside-LEFT-wrist governor chip are now absent, canon marking locations remain concealed, and the approved walking pose/outfit/scale remain.  A byte-identical approved canon copy is `Toonville_B01_K01_Ozzy_Pose_Canon.png` (same SHA-256).The old marked-source figure is **rejected and not to be reused**. The corrected character artwork and the finished B01 K01 full-frame composite now have separate explicit canon approvals; video/audio still await approval. Source binary in conversation storage, not verified in GitLab. |
| B01 K01 completed wide composite — CANON | **USER-APPROVED FULL KEYFRAME, 2026-11-16.** `Toonville_B01_K01_Canon_1920x1080.png` (1920×1080 PNG, SHA-256 `1370b36c3ec007493e81ffe310f5c98b4c437cc089812f984a7ef39d66435e8a`) is an identical-byte locked copy of reviewed `Toonville_B01_K01_Composite_Draft_1920x1080.png`. Original draft reconstructed from approved corrected character and exact B01 plate; SHA-256 matches previous saved draft. Non-generative character-only cutout, figure ~416px at electrical cabinet, original mid-step facing camera. **Zero changes outside character alpha matte against locked B01 plate.** Correct left-hand dollar tattoo and inside-left-wrist chip are concealed; bare RIGHT hand, no staff/electricity. B01 K01 and B01 K02 are individually approved and LOCKED. No changes to B01 background or previous C01 keyframes. **Bridge animation, sound and final transition remain unapproved.** Binary archived in conversation, not confirmed stored in GitLab. |
| B01 K02 wide composite from approved character pose | **USER-APPROVED CANON 2026-11-16:** `Toonville_B01_K02_Canon_1920x1080.png` (1920×1080 PNG), byte-for-byte identical to `Toonville_B01_K02_Composite_Draft_1920x1080.png`; SHA-256 `b981d24673d3a1b1178aef9cfd7c8b7cabdcab476469d4e2f20f0f6a2aba274f`. Approved isolated Ozzy pose cut out without generating the background, positioned at the shutter electrical cabinet on the exact locked B01 1920×1080 plate. Anatomical RIGHT hand extends toward the cabinet; LEFT hand tattoo/inner-wrist chip concealed; no staff or electricity. **PLATE-LOCK VERIFIED: zero background pixels changed outside the actual character alpha mask.** User reviewed and approved the full finished image. **Lock keyframe exactly; previously approved B01 plate, C01 frames and original MP4 unchanged. Bridge animation, audio and final video still require their own approvals.** Canon binary is a conversation asset, not yet confirmed uploaded to GitLab. |
| B01 K01 → B01 K02 bridge animation PROMPT | **APPROVED by user on 2026-11-16**, complete prompt archived unchanged at `shot-lists/ep00-loading-bay-continuation/prompts/b01-bridge-video-approved-2026-11-16.txt`. Higgsfield Seedance 2.5 start/end-frame input, K01 → K02; four-second source with continuous final step, rightward turn and anatomical-right-hand lift, fixed camera, no model-generated audio; plan to retime to **2.0333 seconds / 122 frames at 60 fps** to complete the previous video's remaining 30-second duration. **Prompt approval only; no generated video, edited bridge, audio or final clip has been approved.** Exact locked **B01 K02 PNG currently missing from working container** (expected SHA-256 `b981d24673d3a1b1178aef9cfd7c8b7cabdcab476469d4e2f20f0f6a2aba274f`) and must be restored intact, never regenerated, before frame-to-frame submission. |
| B01 K02 restored source for Higgsfield | **RESTORED and verified 2026-11-16.** User reuploaded approved `Toonville_B01_K02_Composite_Draft_1920x1080(1).png` (1920×1080 PNG, SHA-256 `b981d24673d3a1b1178aef9cfd7c8b7cabdcab476469d4e2f20f0f6a2aba274f`) matching exact locked B01 K02. Saved identical-byte `Toonville_B01_K02_Canon_1920x1080.png`. B01 K01 likewise verified by SHA-256. Prepared `Toonville_B01_Higgsfield_Approved_Frames.zip` with start/end images + instructions in conversation attachments. **Image-missing blocker resolved; user-approved animation PROMPT ready; animation/render, review, audio and final clip are NOT canon yet.** Binary backup to GitLab still pending. |
| First Higgsfield-generated B01 bridge MP4 | **RECEIVED AND REVIEWED — DRAFT ONLY, NOT CANON (2026-11-16).** `higgsfield-0c1d1b80-29bf-4e0d-b91f-86510b8cb664.mp4`, **4.0333 seconds, H.264, 910×512, 30 fps, 121 frames, no audio**. Nine-frame review shows Ozzy finishing walking step, turning to cabinet and raising anatomical RIGHT hand, without obvious mirrored body/extra limbs. However, **plate-lock test FAILS**: static original B01 plate changed/redrawn in video frames, even though source video's background is visually steady; source endpoints also not pixel-identical to approved K01/K02. Exact plate cannot be certified. Remains unapproved for final edit. Needs **new separately approved prompt** for non-generative character isolation/recompositing on the immutable B01 plate, then new review; conforming to 2.0333 seconds at 720p/60fps is still pending. Original approved stills, prior clip, and GitLab animation prompt remain unchanged. |
| B01 non-generative plate-lock motion recovery, first pass | **APPROVED CORRECTION ACTION, RESULT DRAFT/NOT CANON 2026-11-16.** User approved extracting Ozzy from the uploaded 4.0333s Higgsfield video and compositing over exact locked B01 plate. Completed 121 **lossless 1920×1080 PNG frames**, review MP4 `Toonville_B01_PlateLocked_MotionCorrection_REVIEW_4sec.mp4` (1920×1080, 30fps, silent, same 4.0333s; SHA-256 `6d9230bccd55e91dc2ac13d0c32018c8118f3b7092334df361ab9e0b68487f24`), 9-frame contact sheet and full background audit. **PASS on PNG pixel-lock outside actual character alpha mask: 0 mismatches, all 121 frames; exact canon K01 first frame and K02 last frame.** **FAIL on visual/anatomy/continuity QC:** cabinet vent/stripe artifacts near face and arm, ghost edges on pants/shoes, lower-resolution intermediate figure, and endpoint jumps (frame 0→1 character-region MAD 26.63, 119→120 MAD 21.22, median adjacent MAD 1.03). Compressed preview cannot pass a lossless pixel audit; PNG masters are verification source. **NOT canon, NOT retimed to 2.0333 seconds, NOT mixed with sound, NOT spliced into first 30-second episode.** Source stills and background unchanged. New correction/retry requires separate prompt and user go-ahead. Video, report, images and script presently only conversation storage, not GitLab binary backup. |
| B01 non-generative motion correction PASS 2 | **ACTION APPROVED BY USER, RESULT DRAFT / NOT CANON, 2026-11-16.** Attempted broader mask recovery but rejected because it introduced additional cabinet/character contamination. Completed narrow, subtractive-only character-mask trim adjacent to Ozzy's balaclava to reduce vent artifacts while keeping all source/plate keyframes immutable. `Toonville_B01_PlateLocked_MotionCorrection_PASS2_REVIEW_4sec.mp4` (4.0333 s, H.264, 1920×1080, 30fps, 121 frames, silent; SHA-256 `6a94edd7f927436f0a93b2bb5c00be85ebd95e562c0a6140ffcd13e1f62629d8`). 121/121 master PNGs validated readable; first/last decoded images match approved locked K01 and K02 exactly. No corrected pixels outside the first-pass character area (which previously passed all-frame plate audit); spot checks confirm zero changes to the locked B01 background. **VISUAL QC FAILS:** facial lettering/mask remain softer than approved stills; ghosted shoe/leg edges and abrupt 0→1 and 119→120 visual discontinuities remain; conservative recovery cannot manufacture missing character data. Details/figures in `b01_review/B01_PASS2_Review_Audit.json` and `B01_PASS2_9Frame_Contact_Sheet.jpg`; review ZIP `Toonville_B01_PASS2_Motion_Correction_REVIEW_Pack.zip` contains preview, comparison, script and audit (not huge PNG masters). **This is not user-approved canon; do not retime, add sound, or splice.** Approved locked plate, original stills and previous source footage are unchanged; further fix needs a separately approved prompt. |
| B01 K01/K02 character-only grey-background video references | **BOTH GREY REFERENCE IMAGES USER-APPROVED CANON FOR ANIMATION INPUT, 2026-11-16.** Created without generative imaging from exact approved pose artwork at original keyframe coordinates: `b01_character_only/Toonville_B01_K01_CharacterOnly_Grey_REVIEW_1920x1080.png` SHA `ab60e2a0e8987bccfea952e4ccc26d73a8ecd69232dfb36eac8ac656c2f3c13d`; `b01_character_only/Toonville_B01_K02_CharacterOnly_Grey_REVIEW_1920x1080.png` SHA `7b61078233da48a4dd04aff807eb697fd773cd37b498b44b9cdc1190d749125d`. Both 1920×1080 on uniform `#808080`, with original Ozzy artwork and same screen-space sizes and poses as locked K01/K02; no pixels outside character mattes differ from grey. K01 forward composite exactly reconstructs canon; K02 invert matte based on original canon/plate/character source to within 0.0013 mean RGB absolute difference on changed pixels. **User reviewed and explicitly APPROVED both images as B01 character-only animation references.** Identical-byte locked copies: `b01_character_only/Toonville_B01_K01_CharacterOnly_Grey_CANON_1920x1080.png` and `b01_character_only/Toonville_B01_K02_CharacterOnly_Grey_CANON_1920x1080.png`, retaining the two SHA-256 checksums above. Archive `Toonville_B01_CharacterOnly_GreyReferences_REVIEW.zip` SHA `67d22a53754979df6b973845c4ba0eccb9c11faeb2a48d9c25bcf20ecb18b738`, includes both references, comparison, verification and code. Next gate: present/confirm the complete character-only Higgsfield prompt and receive a **separate generation go-ahead**. Canon copies packed in `Toonville_B01_CharacterOnly_Grey_CANON_References.zip`; previous review ZIP retained unchanged. No B01 motion render, sound, retiming or final composite canon; locked full-scene assets untouched. |
| B01 character-only Higgsfield animation prompt | **USER-APPROVED 2026-11-16, VIDEO NOT GENERATED OR APPROVED.** Both flat-grey K01/K02 characters now canon animation inputs. Exact full user-visible prompt archived verbatim at `shot-lists/ep00-loading-bay-continuation/prompts/b01-character-only-video-approved-2026-11-16.txt`; the internal `DRAFT — AWAITING APPROVAL` heading is historical because text is preserved word-for-word and this workflow row captures subsequent approval. Seedance 2.5 image-to-video, 4-second source, approved grey-only reference K01 start and K02 end, static camera, Ozzy final step → turn → anatomical RIGHT hand lift, uniform flat grey `#808080`, audio OFF, NO alley or additional objects. **The user's "Approved" authorizes rendering the exact prompt, not canonizing the video.** Source image originals and locked B01 full-scene keyframes/plate unchanged. Next: generate in Higgsfield (external or connected app), review rendered motion/anatomy/grey-frame uniformity, ask for result approval; only then propose character-only composite to unchanged B01 plate. No sound/retime/splice yet. |
| Three MP4s joined, 48-second review assembly | **USER-REQUESTED MERGE COMPLETE, NOT CANON (2026-11-16)**: in upload order, original `Toonville_iPhone_Compatible(2).mp4` (27.9667s, with audio) + first rendered B01 `higgsfield-0c1d1b80-29bf-4e0d-b91f-86510b8cb664(1).mp4` (4.0333s, silent, earlier QC failed plate lock) + `higgsfield-135ca31e-66ec-404f-a66f-18354c080873.mp4` (16.0333s, silent Orion confrontation). Wrote `Toonville_Three_Videos_Merged_REVIEW_48sec.mp4`, approx **48.047s**, **1280×720 H264, 60fps, AAC stereo**; SHA-256 `8ae5c922a1761f38069c57e945b33cbc43bd174f4ca1acfaeb3888938e4c15ee`. Hard cuts, no scene retiming, original audio preserved and silence added for two silent sources. All three original videos kept unchanged. **A review edit only, not final 30-second deliverable and not approved animation canon**. Future continuity and timing edits require new review/approval. |
| Three-file non-generative Toonville review assembly | **MERGE OPERATION USER-APPROVED (2026-11-16); OUTPUT GENERATED/REVIEW ONLY, NOT CANON.** Combined source `Toonville_iPhone_Compatible(2).mp4` (27.966667s, with audio) then `higgsfield-0c1d1b80-29bf-4e0d-b91f-86510b8cb664(1).mp4` (4.033333s, silent) then `higgsfield-135ca31e-66ec-404f-a66f-18354c080873.mp4` (16.033333s, silent), exact straight cuts at 27.966667 and 32.000000; output `Toonville_Episode00_ThreeClip_Merge_REVIEW_48sec_720p60.mp4` **48.033333s, 2882 frames CFR 60fps, 1280×720, H.264/AAC**, SHA-256 `a7724d04aa24006536481efc4513e0d21d74a24971639e1c9818b76b5de2844c`. Original audio preserved during first clip; silent AAC remainder; no new sounds, actions, cuts, blending or interpolation. All-frame decode passed. First assembly attempt had one-frame cut timing drift, rejected; rebuilt with individually normalized segments and explicit per-clip concat durations. Cut frames visually match sources at output frame 1678 and 1920. Original inputs and canon assets unmodified. Review ZIP `Toonville_Episode00_ThreeClip_Merge_REVIEW_Pack.zip`, visual joins sheet, QC JSON are conversation artifacts only, not GitLab binary backups. **The 48s result is NOT canon; a valid 30s installment still needs separate editorial plan/approval.** Await user review/acceptance. |
| Uploaded video → C01 continuity bridge | Source `Toonville_iPhone_Compatible(1).mp4`: **27.9667s, 910×512 at 30 fps**, audio present. Last frame shows Ozzy still walking toward camera beside shutter, not touching cabinet. A direct cut to locked K01 is a jump. **Bridge timing/action remain PROPOSED, not approved:** 2.0333s (122 frames at 60 fps) of final step, turn toward panel and raised bare anatomical right hand, completing the first 30s installment before a motivated cut to locked C01 K01 at opening of next installment. **The empty B01 camera-specific background plate is now individually canon-approved**, and the B01 Ozzy character end pose is now separately approved; the **finished B01 K02 composite is now separately canon-approved**; the B01 bridge animation **prompt has now received separate approval**; actual generated animation, motion/audio verification and final video still require independent review and approval. No old frames or plates are changed. |
| Ozzy electric-attack style reference experiment | **Generated, NOT approved as image canon:** original `02897314-B57F-4361-A687-2E4486D80A4F.png`; first wrong-source restyle `a_highly_detailed_gritty_comic_anime_cel_shaded_i.png` rejected; corrected grit-shaded illustration `ozzy_s_electric_guardian_stance.png` created from the correct unmasked electric-attack reference, still awaiting individual user approval and left-hand/wrist/tattoo/lettering/anatomy checks. Preserve original approved character assets. Neither illustration nor a new character design has been canonized by this experiment. |
| Orion 20-second continuation C01–C07 | User-directed **proposed storyboard segment**, not yet a canon final clip. The C01 plate, its reaching poses and both C01 keyframes, and the B01 bridge plate and both its keyframes, are individually canon (rows above). The C01 and B01 animation prompts are approved; the B01 renders and the 48-second review cut are drafts. C02–C07 await review. Finished clips still follow the full 30-second, 720p, 60-fps spec. |
| Bounty-hunter rifle `PROP_005` object sheet | **User-approved canon 2026-11-16**; moderate (~100 cm target) grey sci-fi prop with top scope and circular blue-white side details on both sides; reference PNG retained in conversation assets, **not yet copied to the GitLab production object directory** |
| SH005 K01–K07 | Seven separately approved canon keyframes |
| SH006 K01 | Approved with a frame-specific regenerated-background exception |
| SH006 K02 | Approved on unchanged `LoadingBay.png` |
| Additional SH006 cross-alley plate `SH006_New_Standoff_Plate_Candidate_1920x1080.png` | Approved **additional** locked camera view; previous plates stay canon |
| Scout armour turnaround | Rejected draft; established standard bounty-hunter armour still wins |
| Ozzy rear-three-quarter and right-facing character elements | Rejected drafts (hand tattoo/chip positions; New Era flag side) |
| Rifle-holding bounty-hunter isolated element | Generated, not individually approved |
| Isolated comet and aerial walking Ozzy | Generated, not separately approved |
| SH006 five-second silent animated MP4 | Draft, not canon |
| Videos made so far | Tests, kept for future reference, as the user set on 2026-11-21, not part of the series. No more video is made until most of the story is written in STORY.md, and the series' storyboard then starts from the beginning of the story |
| Complete 30-second clip with audio | The test video is `Toonville_iPhone_Compatible(2).mp4`, made in other work, with sound: 27.97 seconds, 910×512, at 30 fps. The user confirmed on 2026-11-21 that it's the test video. The B01 bridge, about 2.03 seconds, was planned to bring it to 30 seconds, and waits, like all video work, until most of the story is written. It's a test, kept for reference |
| This project's composited set, in the shot list: sh001 k01–k02, sh002 k02, sh003 k02, sh004 k01–k02, sh005 k01–k03, sh006 k01–k02 | Approved in this project, and chosen by the user for the clip; sh005's and sh006's names overlap with the rows above (see README) |
| Crystal Tower interior layout | **Set by the user 2026-11-16**, top to bottom: spire, ship's mechanic room, control room, cafeteria, public tower down to the ground floor and main entrance, medical wing, Lebensborn. More rooms to come; see README's Inside the Crystal Tower |
| Crystal Tower control room | **Look user-approved canon 2026-11-17**: the dormant four-panel sheet, the reverse angle and the oblique floor-plan view, with the sealed gate set at 10 ft × 6 ft and the Scale Study 01 composite canon; the sections above hold each record. Its activated state, mechanisms and other dimensions are TBD |
| Lebensborn containment chamber, once the pod room | **Look user-approved canon 2026-11-23**: its wide view and its view with Wave, in `locations/crystal-tower/pod-room/`. Wave is in the third pod on the right, counted from the doorway, as the user chose on 2026-11-26, in his combat skin with his headphones down. The other test subjects stay featureless shapes for now, with two more to be added further into the story. Its ceiling has exactly eight small, round pale-yellow lights, one above each pod, and the pods glow a brighter pale powder blue, with a violet strip kept above each pod, as the user chose on 2026-11-26; the approved views' differences are listed in README. Its doors are automatic sliding doors, 10 ft tall and 6 ft wide, in the front wall, facing the sealed back wall, and were set as the way to the medical wing. The wing now sits on the level above and looks down on the pods from an open gallery, a railed balcony jutting out over the containment chamber from its front wall, above the corridor doors, its underside 4 m up, like Orion's DJ platform, with a railing of glass panels in a steel frame, running the full width of the front wall and reaching about 3 m (10 ft) out over the room, and the main lift is the way down from it, so the doors now open onto a corridor to other parts of the basement, leading to one of Lebensborn's hidden ways in and out, which only the staff and Ozzy know. The corridor is built of the same cool blue steel panels, but narrower and dimmer, lit by a single line of white ceiling panels whose light fades toward the hidden way, so its end sits in shadow. The hidden way looks like a dead end: a plain steel panel with no handle, light or seam, which slides aside without a sound when someone who knows the way presses one particular spot on it, at about hand height near its right edge, with nothing to mark it. The main lift connects it to the rest of Lebensborn below and to the medical wing above, and opens in the right wall near the back corner, across from the panel, through an 8 ft tall, 5 ft wide sliding door that matches the room's steel panels. Its shaft runs up inside the right wall, and on the wing's level it opens into a short steel corridor behind that wall, which runs forward to the wing, so nobody has to cross the open room, and ends at a sliding door into the wing matching the lift's door, 8 ft (2.44 m) tall and 5 ft (1.52 m) wide in the same cool blue steel, and above the wing it carries on up to a hidden stop on the ground floor that only the staff can call, with a key card: it sits behind a plain wall panel in a staff-only back corridor off the main entrance, with no button or light on the public side. The room is the same size and width as Orion, 20 m (66 ft) wide and 30 m (98 ft) deep, with plenty of space for its eight pods, four down each side, and a 9 m ceiling, where its approved views draw it lower. Its panel view, approved the same day, shows the doctor's bypass controller in its dock in a panel on the left wall, by the last pod. The panel controls the pods and shows their vitals. Characters stand on the open floor down the middle, along the floor grates between the pods. In quiet scenes, the glossy floor and the pods' glass mirror the pale-yellow ceiling lights and the violet strips softly; how they react at tension and at a climax is TBD. The medical wing above has plenty of space, 20 m (66 ft) wide, matching the front wall, and 12 m (39 ft) deep, is built of the same cool blue steel panels, and holds operating tables, lab benches, monitors and holding cells, lit by harsh, clinical white surgical lamps, a warmer white than the cool white the containment chamber's ceiling panels had until 2026-11-26, their hex code to be sampled from its first approved sheet: large round lamps, one over each operating table, each hanging from the ceiling on a jointed steel arm so it can swing into place. Its four operating tables, each a narrow steel table on a single central pedestal in the walls' cool blue steel, with a thin pale padded top, run down the middle under the lamps, with four benches along the gallery side, each a long steel bench in the same cool blue steel at 91 cm (3 ft), with a pale work top and shelves underneath, and one monitor on the wall above each, a wide flat screen in a thin steel frame in the pod consoles' screen blue, showing pale graphs and vitals with no lettering, two benches either side of a wide, doorless opening in the middle of that wall, straight onto the gallery, about 3 m (10 ft) wide and running from floor to ceiling, and four glass-fronted holding cells along the opposite wall, each about 2.5 m (8 ft) wide and 3 m (10 ft) deep, their glass running from floor to ceiling, each opening through a narrow sliding glass door set into its front, in the same steel frame, that locks from the room side only, and each almost bare inside, with only a narrow steel bench along its back wall in the same cool blue steel, lit by one white ceiling panel, on the same glossy pale blue floor as the containment chamber, which mirrors the surgical lamps, under a ceiling 15 ft (4.5 m) high. Tall supply cabinets in the same cool blue steel, with glass doors like the cells' fronts, line its two short end walls, and the door from the lift's corridor is in the right end wall, with the cabinets on either side. Its ceiling is the same cool blue steel, with vented ducts, the lamps' arms mounted on it and no other ceiling lights, and it's set at night. Characters stand in the aisle beside the tables. Its first location sheet is an establishing wide shot from low in front of the cabinets on its left end wall, looking along the room to the door in its right end wall, with the benches and the gallery opening on the left and the cells on the right, as the user chose on 2026-11-26; its prompt is a draft in `locations/crystal-tower/medical-wing/prompts.txt`, not yet sent. The glass cell fronts and the gallery's glass railing mirror the surgical lamps, and the monitors flash the accent of the character the scene reacts to when tension rises; at a climax, the accent spreads from the monitors to the glass and the lamps' reflections, and the rest of the room dims so the character stands out. Inside, the lift has the room's cool blue steel panels, with white light panels overhead, and its car is about 3 m deep and 2.5 m wide, with a 3 m ceiling. See README's The Lebensborn containment chamber |
| Dr. Heyes's bypass controller | **Object sheet user-approved canon 2026-11-25**: `characters/heyes/objects/heyes-bypass-controller.jpg`, which sets its look over the containment chamber's panel view, approved 2026-11-23. Its dock, in the containment chamber's panel, controls the pods like the panel and lets the doctor bypass the control room, granting him access, and charges the controller. Out of its dock, the controller is portable and lets him bypass the control room's door. It's about 25 cm tall, 15 cm wide and as thin as an iPhone, under 1 cm, where its object sheet draws it about 5 cm thick; see README's Dr. Erich Heyes |
| This project's test-video clips | Seven Seedance 2.5 prompts written, with the grit-shaded master line, one per pair of this project's keyframes, about 217 credits in all at 720p. Shot 1's prompt (4 s, 28 credits) was shown. Dropped by the user on 2026-11-21, after they confirmed the test video made in other work; none was sent |
| Video tool | Higgsfield's Seedance 2.5, chosen by the user, at about 7 credits a second at 720p, with its audio off. Clips are conformed to 1280×720 at 60 fps, the in-between frames made by frame interpolation on this project's machine, at no credit cost |

- [ ] **Track separate approvals:** each element, plate, keyframe and animated clip has its own status, source filename and known differences. Approval of one full frame is not a blanket approval of reusable character features or motion.
- [ ] **Respect camera-view ownership:** the new SH006 plate is separate from `LoadingBay.png`. Never overwrite either approved source; use the assigned camera position for each composite.
- [ ] **Repair character-only drafts before compositing:** the dollar-sign tattoo remains on the web of Ozzy's left thumb and index finger, the chip flush on the inside of his left wrist, and the balaclava flag on his left. The original bounty-hunter armour sheet remains authoritative.
- [ ] **Animation approval stays separate:** the five-second test clip is only a draft; inspect motion, anatomy, exact plate pixels and sound before final canon approval.

## Subsequent production approvals — 2026-11-24 to 2026-11-26

These are additive production checkpoints, not approval to generate new artwork or mark the entire backdrop complete. The 2026-11-16 checkpoint, updated 2026-11-21, remains in force.

| Reference or decision | Status |
|---|---|
| AL002 camera/movement reference (2026-11-24) | Canon route planning reference; MT-00 Rev01 geometry unchanged. FWD and REV have separate locked plates. `CAM-TRACK` remains proposed. Not stored in this repo yet. |
| Lebensborn corrected controller docking image (2026-11-25) | Exact approved 1448×1086 composite; historical source and approved object sheet retained; changed generation source rejected as a console replacement. Not stored in this repo yet. |
| Lebensborn controller operation reference (2026-11-25) | Canon 1920×1080 operation reference; seven controls, three indicators and blocked-restoration beep as recorded in README.md. Not stored in this repo yet. |
| Wave's release (2026-11-25) | Approved story sequence, not approved storyboard, animation or sound mix. |
| Lebensborn chamber and entrance (2026-11-26) | Approved layout, lighting, name and door specifications recorded in README.md and STORY.md; no additional shot or art approval is implied. |

- [ ] **AL002 route continuity:** check R003 → footbridge → charging wall on traveller's right → R001; reverse view follows the opposite order. Use `CAM-AL002-FWD` and `CAM-AL002-REV` only with their own approved plates. The transition towards AL001 via R001 is off-screen. Do not use `CAM-TRACK` until separately approved, or resolve the cabinet mismatch by modifying a locked plate.
- [ ] **Controller continuity:** use approved object sheet and operation reference; check Dr. Heyes's cybernetic RIGHT hand, seven controls and three indicators without mirroring. Check stasis, closure and lock as distinct states. An invalid restoration attempt produces one short electronic beep, without automatic closure, locking or restoration. Do not invent dial numbering, timing or other sounds. The approved operation reference retains its original draft caption; the dated approval supersedes that label without editing its pixels.
- [ ] **Wave-release continuity:** use the containment chamber's approved layout in README.md and the story sequence in STORY.md. Before storyboarding, resolve the TBD scene inputs and approve the camera plates it needs. Keep all eight pods in the disturbance, the other seven closed, and Wave's pod closed and locked until Ozzy has left the chamber. Wave awakens while contained; the Tower then unlocks and opens his pod. Keep Ozzy's chip on the inside of his LEFT wrist, Wave's com chip and voice as in his README entry, and the Tower's own-system release distinct from Dr. Heyes's controller. No new action, timing or shot is approved by this checklist.
- [ ] **Approval and backup:** retain the exact approved source artwork, metadata and approval records; reference aliases with old draft captions stay byte-identical. Confirm assets are present before use, and keep unresolved details TBD. The door tint approval changes only the README and STORY specifications, not the production method.

## Files and names

- **Characters:** sheets in `characters/<name>/`, object sheets in `characters/<name>/objects/`, LoRA training sets (not used for now) in `characters/<name>/lora/`.
- **Size chart:** `characters/size-chart.jpg`.
- **Shot lists:** one per scene in `shot-lists/`, named after the scene, for example `shot-lists/test-video-alley.md`, with its approved storyboard in a folder of the same name beside it, one frame per shot named `ep<NN>-sc<NN>-sh<NNN>-storyboard.jpg`, for example `shot-lists/test-video-alley/ep00-sc01-sh001-storyboard.jpg`.
- **Locations:** `locations/<location>/<location>-<view>-<day|night>.jpg`, for example `locations/corner-store/corner-store-wide-night.jpg`.
- **Shots:** named `ep<NN>-sc<NN>-sh<NNN>-k<NN>.png` for keyframes and `ep<NN>-sc<NN>-sh<NNN>-plate.png` for the background plate, for example `ep01-sc03-sh012-k02.png`. A shot with more than one camera position has a locked plate for each one, named by letter or by the keyframe it's for, for example `-plate-a.png` or `-plate-k03.png`. Each shot folder keeps a `prompts.txt` with every prompt, seed and setting used, and each keyframe's plate and the result of its pixel check. Shots will grow large, so keep them in your production storage rather than in this repo. Files made in a cloud session are lost when the session ends, so download each approved plate and keyframe as soon as it's approved, for example as one zip per scene. The repo keeps the scripts that rebuild them from the original generated images.

## Mandatory visual-production continuity gate

Use the [Toonville continuity skill](.agents/skills/toonville-continuity/SKILL.md) before and after every visual-production operation. README.md, STORY.md and WORKFLOW.md remain the sources of truth; the skill enforces them and does not establish new visual or story canon. Resolve shot-specific natural visibility before generation; concealed canonical markings must remain concealed. Obtain a fresh go-ahead for each generation, edit or retry. Immediately deliver the actual download link, filename, resolution, approval status and inspection findings after every generation, including rejected results. Preserve locked plates and audit lossless composites using the [pixel verification script](.agents/skills/toonville-continuity/scripts/audit_plate.py); a passing pixel audit does not replace visual inspection or user approval. If a recurring defect persists, change the correction method rather than repeating failed full-image redraws. Until directed otherwise, continue still plates and keyframes, not video.

## Mandatory surgical-edit gate — 2026-11-30

Follow the [Toonville surgical edit skill](.agents/skills/toonville-surgical-edit/SKILL.md) before every amendment, correction, plate revision or composite. The user's requested changes are the exclusive allowlist. All approved assets remain immutable; use existing approved frames, plates, props and vehicles rather than redesigning them. Predeclare and hash the exact edit mask and protected submasks before execution, preserve all other pixels, and verify with the pixel audit. Do not regenerate a whole scene for a local amendment, invent text, or accept changes to unrelated geometry, direction, camera, lighting or character features. A failed or unverifiable edit is not a successful edit. If the tool cannot isolate the authorized region, stop rather than redraw the scene. Save each approved amendment as a separate version.

## Mandatory scene-cohesion gate — 2026-12-01

Follow the [Toonville scene cohesion skill](.agents/skills/toonville-scene-cohesion/SKILL.md) for every character in every background, before prompting, during compositing and before presenting the finished frame. Inspect the actual camera plate and record its light sources, direction, colour, intensity, shadow and ambient fill at the character's position. Match the character's lighting, shading, exposure, depth and physical contact to that environment; no independent character glow, halo or spotlight. Only story-authorized emitting effects may glow. Use a separate working character layer for any needed grade and keep approved source artwork immutable. Reject pasted-on lighting or false contact even when the pixel audit passes. Shadows, reflections or spill outside the character mask still require separately authorized and approved plate revisions. Apply the same gate throughout any future authorized animation. Do not revise previous approvals without explicit instruction.


## 2026-12-03 — Ozzy reference status and next production step

- [x] Approved unarmed outfit boards and golden staff object sheet retained.
- [x] Lepus presentation reference, locked eleven-star/thirteen-connection geometry and SKIN_010 white-star/gold-line variant approved.
- [x] Corrected unarmed SKIN_010 emblem board approved (`Ozzy_SKIN_010_White_Star_Emblem_Corrected.png`); existing documented drawing exceptions do not become canon.
- [x] Dual-state SKIN_010 equipped board: user-approved exact artwork on 2026-12-03. Earlier rejected drafts remain rejected. Known continuity deviations are image-specific; see README approval record. Archive original without modifying it.
- [x] SKIN_001 masked main outfit dual-state equipped board — exact artwork user-approved 2026-12-03; known exceptions recorded below.
- [x] SKIN_002 unmasked main outfit, jacket on, hair up, dual-state equipped board — exact artwork user-approved 2026-12-03; known exceptions recorded below.
- [x] SKIN_003 unmasked main outfit, jacket on, hair down, dual-state equipped board — exact artwork user-approved 2026-12-03; known exceptions recorded below.
- [x] SKIN_004 shirtless, hair down, dual-state equipped board — exact artwork user-approved 2026-12-03; known exceptions recorded below.
- [x] SKIN_005 shirtless, hair up, dual-state equipped board — exact artwork user-approved 2026-12-03; known exceptions recorded below.
- [ ] SKIN_006 jacket off, hair up, equipped draft rejected; pending external correction/review. Do not treat it as approved.
- [x] SKIN_007 jacket off, hair down, manually corrected equipped board — exact artwork user-approved 2026-12-03; residual exceptions recorded below.
- [x] Masked, jacket off, dual-state equipped board — manually corrected artwork user-approved 2026-12-03; known exceptions recorded below.
- [x] Halloween outfit dual-state equipped board — exact artwork user-approved 2026-12-03; known exceptions recorded below.
- [ ] SKIN_006 equipped repair — deferred at user direction, no further retries unless requested. Review externally corrected sheets when supplied; preserve earlier approvals and source artwork. Nine of ten equipped outfits have recorded approvals, not nine fully verified production masters.


**SKIN_010 dual-state equipped board — user-approved 2026-12-03:** Original `ozzy_s_golden_staff_reference_sheet.png`, archived as `Ozzy_SKIN_010_Dual_State_Approved.png`, 1536×1024 PNG, SHA-256 `273ff593429097ae758f651573c832954f3f26786ec6c84afe5152ec03e1a542`. User explicitly said Approved. It shows five neutral views and five extended poses plus waist, grip, prop, emblem and expression details. Approve this specific artwork with known drawing exceptions: retracted staff appears on the camera-facing side of the right profile and is not visible in back; turned extended grip and side need checking against anatomical LEFT; weapon proportions and encrusting are approximate; the enlarged symbol is an approximation of locked Lepus geometry; lettering and small facial details vary. Written anatomy, single-weapon state, exact staff dimensions/construction and locked white-star/gold-line emblem remain authoritative. Do not propagate these deviations. The original artwork is retained in conversation storage; binary upload to GitHub not yet verified. This approval does not change the unarmed sheet, weapon object sheet, emblem master or plot.


## 2026-12-03 — Empty holding chamber location plate

- [x] **Empty holding chamber — interior establishing plate, user-approved 2026-12-03:** `Toonville_Holding_Chamber_Interior_APPROVED.png` (original `empty_futuristic_holding_chamber.png`), 1672×941 PNG, SHA-256 `22a9bbcbde40bd9d6a056286bedfa150e8930a57c04671bf96be49aa63740cfa`. Exact original is archived in conversation storage, not verified in the repository. This is a separate small holding chamber in the hidden Crystal Tower basement, not the eight-pod Lebensborn containment chamber; its specific occupant and story use are not established. Quiet nighttime interior, empty, no windows or indoor rain. 3 m wide across the glass front, 4 m deep, 2.44 m ceiling; blue steel walls and ceiling `#4E7498`, glossy pale blue square-tiled floor `#7190BB`, one warm white ceiling panel `#FDF9EC`. Full-height framed glass front: from inside facing outward, 2 m fixed pane on the left, closed 1 m sliding glass door on right, locks on corridor side only; small dark indicator above round keyhole on narrow corridor-side steel plate. Across the glass, 4.5 m wide corridor runs left/right, same materials, one line of cool white ceiling panels `#EFEEF0`, lit to the left fading toward shadow and a dead end on the right; plain steel opposite wall. Preserve reflection and lighting continuity, no furnishings, signage or characters. Image exceptions: corridor ceiling panels are visible through glass rather than concealed; perspective gives approximate rather than measured dimensions; original prompt used the historical November 23 style, but exact approved image remains locked and all new prompts use current hybrid. No changes to prior story or location plans. Future reverse angle must preserve the layout; viewed from corridor, the door is viewer-left and the fixed pane viewer-right. Do not regenerate or modify this approved plate.
- [x] **Empty holding chamber — reverse establishing plate, user-approved 2026-12-03:** `Toonville_Holding_Chamber_Reverse_APPROVED.png` (original `sterile_chamber_through_glass.png`), 1672×941 PNG, SHA-256 `b77f6f239293e9d4950be133492986df06fff4ef0e580e3d8d370af00fc8afcb`. Exact original preserved. Separate resize-only production derivative `Toonville_Holding_Chamber_Reverse_1920x1080.png`, SHA-256 `044d6943bbbb56102d5dcef7260b7c49e091544a95a7e761912587b24f2f0e73`, no crop, negligible aspect-ratio adjustment. New camera in corridor facing chamber: closed sliding door viewer-left, fixed pane viewer-right, corridor-side indicator and keyhole, plain steel back wall, warm white ceiling panel inside, cool ceiling panels outside, glossy tiled flooring and glass reflections. Empty, no characters or new story events. Room dimensions are approximate visually; corridor side-wall perspective limits the visible lateral passage. Written layout remains authoritative. Interior original reverified against recorded SHA-256 `22a9bbcbde40bd9d6a056286bedfa150e8930a57c04671bf96be49aa63740cfa` unchanged. Both camera views locked; use exact assigned approved plate for future composites. Image binaries are archived locally, not verified in GitHub.


## 2026-12-03 — SKIN_001 equipped approval

**Retracted staff placement — reaffirmed by user 2026-12-03:** PROP_001 is ALWAYS at Ozzy's anatomical LEFT waist when retracted: viewer-right in front, viewer-left in back, visible on left profile only when unobstructed, and naturally hidden in right profile if the body or clothing blocks it. In three-quarter views use anatomical left, not whichever side faces the camera. Never force visibility or relocate to the right. Extended state remains anatomical left hand; exactly one staff in any pose.

**SKIN_001 dual-state equipped board — user-approved 2026-12-03:** `Ozzy_SKIN_001_Dual_State_Approved.png` (original `a_clean_anime_character_turnaround_pose_sheet_on_a.png`), 1536×1024 PNG, SHA-256 `16395108cd90bb0b023b4e1c94dd59adee093e59a1aa844fd8c7d877cd2d89c5`. User explicitly approved the exact artwork after inspection. The five neutral views show the retracted staff at anatomical left waist, including natural concealment in right profile. The five extended views demonstrate natural holds and combat poses. Known exceptions: extended rear pose holds the staff in anatomical right hand; visible chip is on outside rather than inside of left wrist; hand tattoo is not correctly positioned in thumb/index web; the generation altered poses and removed detail panels despite the narrow requested edit. These exceptions are restricted to this approved image. Never reproduce them as canon. The original unarmed outfit, independent object sheet and written specifications remain authoritative. This is an approved reference image, not a successful pixel-preserving surgical edit. Original image is archived in conversation storage; binary not verified in repository.


## 2026-12-03 — SKIN_002 equipped approval

**SKIN_002 dual-state equipped board — user-approved 2026-12-03:** `Ozzy_SKIN_002_Dual_State_Approved.png` (original `ozzy_character_turnaround_and_staff_poses.png`), 1536×1024 PNG, SHA-256 `e234ea43b1c86e3d2db9c3ac104a1e9d29028b06023ad9f5f56add86155955ec`. User explicitly approved the exact artwork. Five neutral turnaround views show the 30 cm retracted staff at anatomical left waist or naturally concealed (right profile); five extended weapon views demonstrate holds and combat stances. The minimal two-row layout follows asset relevance. Known visual exceptions: rear extended pose uses anatomical right hand, forward thrust appears right-handed, governor chip is incorrectly visible on dorsal hand/wrist, small face tattoo lettering is incomplete or inaccurate and weapon lengths/encrusting are approximate. These are image-specific exceptions, not new canon. Preserve the approved original and all existing unarmed/prop sheets; do not copy the errors to future views. The binary is archived in conversation storage and included in `Toonville_Approved_Asset_Backup_SKIN_002.zip`; repository binary upload not performed.


## 2026-12-03 — SKIN_003 equipped approval

**SKIN_003 dual-state equipped board — user-approved 2026-12-03:** `Ozzy_SKIN_003_Dual_State_Approved.png` (original `a_detailed_character_turnaround_pose_sheet_in_a_st.png`), 1536×1024 PNG, SHA-256 `99c3021e2b919a664f54ec8ee1c6e433475fd135b363d4ef9bbe54f9db7a3f99`. User explicitly approved the exact artwork. Five neutral turnaround views show the retracted staff at anatomical left waist or naturally concealed in right profile; five deployed views show natural holds and combat stances. Hair down, bomber jacket on, no mask, minimal two-row layout. Known exceptions: the forward thrust and rear extended pose use anatomical right hand; visible governor chip and dollar tattoo are incorrectly placed on dorsal hand/wrist; small face lettering is not reliably legible; staff encrusting and proportions are approximate. The written left-hand/left-waist, tattoo, implant and weapon geometry canon remains authoritative. These exceptions apply to this exact approved image only. Retain existing unarmed and prop sheets. The original is archived without modification in conversation storage and `Toonville_Approved_Asset_Backup_SKIN_003.zip`; binary upload to repository not performed.


## 2026-12-03 — SKIN_004 equipped approval

**SKIN_004 dual-state equipped board — user-approved 2026-12-03:** `Ozzy_SKIN_004_Dual_State_Approved.png` (original `oswald_s_ten_view_combat_reference_sheet.png`), 1536×1024 PNG, SHA-256 `ca6c8643be23e95a0e8fc5fc097463da7d5f1b532edd4c1e24df3bba7db5d13c`. User explicitly approved the exact artwork. Shirtless, hair down; five neutral views show the retracted staff at anatomical left waist or naturally concealed in right profile, and five extended views show holds and combat poses. Known drawing exceptions: the back neutral view omits the left upper-arm leopard print; the second extended pose appears to include an extra waist diamond/weapon element; the forward thrust and rear extended pose use anatomical right hand; the fourth extended pose appears to show markings on both arms; the visible chip and hand tattoo are incorrectly placed on exterior surfaces in some views. Small face lettering and chest script, skin tone, staff proportions and diamond coverage are approximate. The written rules remain authoritative: one staff per pose, retracted at anatomical LEFT waist, extended in LEFT hand; leopard print on LEFT upper arm only; dollar sign in LEFT thumb/index web; chip flush inside LEFT wrist; exact canonical tattoo text and staff construction. These exceptions apply to this exact image only. Preserve the approved unarmed and prop sheets. Original archived unchanged in conversation storage and verified cumulative `Toonville_Approved_Asset_Backup_SKIN_004.zip` (30 entries); image binary not uploaded to GitHub.


## 2026-12-03 — SKIN_005 equipped approval

**SKIN_005 dual-state equipped board — user-approved 2026-12-03:** `Ozzy_SKIN_005_Dual_State_Approved.png` (original `oswald_ozzy_weapon_turnaround_sheet.png`), 1536×1024 PNG, SHA-256 `d2d81aee16cee126751f6a0413f57a8d1284c0c2bc1cc22ed186c8c223b50f2a`. User explicitly approved this exact artwork. Shirtless, hair up; five neutral views show the retracted staff at anatomical left waist or naturally concealed in right profile. Extended front, three-quarter and rear poses correctly use the left hand; rear pose now shows the left upper-arm leopard print and correct handedness. Known drawing exceptions: the forward thrust appears right-handed and lacks a clearly visible lower diamond end; fourth extended pose is right-facing rather than the requested left profile, with handedness/face marking consistency unclear; chip appears on the exterior wrist in several views, dollar tattoo on back of hand rather than thumb/index web; small facial lettering and chest script, staff lengths and encrusting are approximate. Exact written canon remains authoritative. The approval is specific to this image, not adoption of errors. Preserve unarmed and object references. Original archived byte-for-byte in conversation storage and verified `Toonville_Approved_Asset_Backup_SKIN_005.zip` (31 entries). Binary not uploaded to GitHub.


## 2026-12-03 — SKIN_007 manual correction approval

**Manual marking correction and natural occlusion (user directive, 2026-12-03):** Use `LeftHand .jpeg` and `ChipOS(2).jpg` as the authoritative hand/implant design references, subject to written canon. Manually sketch/trace or retouch localized erroneous tattoos after separate correction authorization; preserve the source and every unauthorized pixel. The dollar sign belongs only in the anatomical left thumb/index web. Remove visible governor-chip depictions whenever the inside of the anatomical left wrist is not naturally visible. No watches, straps, bracelets, external mounts, or invented relocated markings. When the inner wrist is visible, use only the flush approved implant. Do not force visibility. If a localized correction is needed, use manual drawing, paint-out or approved-asset compositing rather than regenerating the whole sheet. Verify the actual result and predeclared mask; a pixel pass alone is not a visual pass. Earlier approved boards retain their exact recorded approvals, but errors must not be inherited as canon.

**SKIN_007 dual-state equipped board — manually corrected version user-approved 2026-12-03:** `Ozzy_SKIN_007_Dual_State_Manual_Approved.png`, 1536×1024 PNG, SHA-256 `45b2704f0b4590987431e85ced93eb1bbcc7b0a93ec29c23a3bdd8e565c8aa43`. The user approved the exact localized correction, not a new general design. Source `ozzy_character_turnaround_and_combat_poses.png` SHA-256 `6616d34dca7341c3c40a6e9cf1c16c55d5c55e6fc2ca7a3dc526c6eb8beff148` remains unchanged. Removed incorrectly placed implant faces and hand markings, drew the left thumb/index-web dollar sign where appropriate, and restored the missing left upper-arm leopard print in the rear neutral view. No generative redraw was used. Predeclared mask `SKIN_007_Authorized_Edit_Mask.png` SHA-256 `918c3a89445c3c0b7358811e081d21889cccb57f43c568859c15e1e88a5416af` (see audit for authoritative mask hash). Actual audit reverified: 2,706 changed pixels, zero outside authorized mask. Residual markings/repaint traces and wrong-handed rear extended staff pose remain image-specific exceptions, not canon. Original, approved correction, mask, comparison, audit and hand references preserved in `Toonville_Approved_Asset_Backup_SKIN_007.zip`. Image binaries not uploaded to GitHub.


## 2026-12-03 — Masked jacket-off equipped manual correction approval

**Masked, jacket off, dual-state equipped board — manually corrected version user-approved 2026-12-03:** `Ozzy_Masked_Jacket_Off_Dual_State_Manual_Approved.png`, 1536×1024, SHA-256 `ddaa62fb9d9325eac622517354b562438d801a70c451870e6884676a4ccee648`. Exact approved file is byte-identical to `Ozzy_Masked_Jacket_Off_Dual_State_Manual_DRAFT.png`. Source `anime_cel_shaded_character_turnaround_sheet.png` SHA-256 `4295bbc48e57f80deb59d2d4433b3f8d0994cbc7496dd3915f76ec7aa64fbf02` preserved. Manual addition only: trace the dollar-sign tattoo from `LeftHand .jpeg` onto the naturally exposed anatomical left thumb/index web in upper front and three-quarter views. Other webs concealed or uncertain were left untouched; no chip was added. No generative redraw. Predeclared `Authorized_Tattoo_Mask.png` SHA-256 `b42a0b4e1b2a85a27c413cbe7eb55d00f3557ba0172314681d24573adfb4dbbd`; independent pixel comparison reverified 62 changed pixels, zero outside mask. Remaining unrelated handedness discrepancies, including right-handed extended side thrust, are image-specific exceptions and not canon. Original, approved correction, mask, contract, comparison and audit included in verified `Toonville_Approved_Asset_Backup_Masked_Jacket_Off.zip` (45 entries). No new outfit ID assigned. Binary upload to GitHub not performed.


## 2026-12-03 — Halloween equipped approval

**Halloween dual-state equipped board — user-approved 2026-12-03:** `Ozzy_Halloween_Dual_State_Approved.png`, source `ozzy_s_ten_view_staff_combat_sheet.png`, 1536×1024 PNG, SHA-256 `bfe4a664f4bac698a5fd91a65f5edc6fdfbc3522afe25bcb2742a3151fcedda1`. Exact approved artwork preserved without modification. Five neutral turnaround views show the retracted staff at anatomical left waist or naturally concealed in right profile. Five extended poses; the rear extended pose incorrectly uses anatomical right hand. Gloves and bodysuit conceal the hand tattoo, governor chip and leopard print correctly. Strong violet outlines, approximated staff dimensions and diamond coverage, and small facial lettering not fully verifiable are image-specific limitations, not new canon. Correct anatomical handedness, natural visibility, locked costume colours and exact weapon construction remain authoritative. No outfit ID assigned. Image is included in verified `Toonville_Approved_Asset_Backup_Halloween.zip` (46 entries); image binaries not uploaded to GitHub. No manual retouch or mask audit was performed on this exact user-approved image. The original unarmed costume reference and original source remain preserved. The user plans external correction of earlier equipped boards; SKIN_006 remains rejected/pending repair.


## 2026-12-03 — Mechanic room visual development

- [x] Forward establishing view approved.
- [x] Reverse establishing view approved with visual exceptions.
- [x] Originals and production derivatives archived and verified.
- [ ] Exact reverse geometry, dimensions, access and machinery functions remain unresolved; do not infer these from aesthetic approvals.
- [x] Cafeteria forward establishing view approved 2026-12-03.
- [x] Cafeteria reverse establishing view approved 2026-12-03; geometry limitations recorded below.
- [x] Public tower concourse forward establishing view approved 2026-12-04.
- [x] Public concourse reverse establishing view approved 2026-12-04; visual geometry limitations recorded below.
- [x] Ground-floor public main entrance forward establishing view approved 2026-12-04.
- [x] Ground-floor main entrance reverse establishing view approved 2026-12-04; visual geometry limitations recorded below.
- [ ] Next: staff-only back corridor visual development, including the existing concealed ground-floor lift stop behind a plain wall panel. Keep the established key-card access and lack of public-side button or light. Do not invent access hardware appearance, precise dimensions or connections without approval. Full prompt and separate authorization required.

**Mechanic room — approved visual references (2026-12-03):** User explicitly approved the forward establishing view and subsequently the reverse establishing view after the geometry and illumination exceptions were disclosed. The room is directly beneath the spire and above the control room. Its approved aesthetic is smooth manufactured royal spacecraft architecture, cloud-white crystal-alloy shells, navy structural recesses, royal-gold trim and rings, faceted crystalline machinery, indigo-violet luminous elements and polished reflective flooring. The forward image depicts a large central crystal assembly with surrounding rings and paired machinery banks; the reverse shows related forms but changes the central assembly, housings and some architecture. Both are approved as exact visual references, **not** proof of matching measured reverse-angle geometry. Stronger crystal illumination than originally proposed, especially in the reverse view, is an image-specific exception. The room is depicted as empty, dormant/low idle. Machinery functions, exact dimensions, access and unseen details remain TBD. No new functions, entrances, power routing or story events are established. Preserve both originals; do not change either to reconcile the differences. Before continuity-dependent shots use the assigned locked camera and verify spatial relationships.

- Forward original `crystal_spire_machinery_hall.png`, byte-identical archive `Toonville_Mechanic_Room_Forward_APPROVED.png`, 1672×941 PNG, SHA-256 `d80634b86fb8ed3b2f0ed772f9496587809de96cf25b3d75d56314900d27cc42`. Resize-only derivative `Toonville_Mechanic_Room_Forward_1920x1080.png`, SHA-256 `a9799b0a48cbe85f3146c96adeb884a1b2eae488619908ef21b381f7bcb95528`.
- Reverse original `a_highly_detailed_anime_style_1990s_cel_shaded_sc.png`, byte-identical archive `Toonville_Mechanic_Room_Reverse_APPROVED.png`, 1672×941 PNG, SHA-256 `7bbc37669bb1b1374418c2b66c76a9493ca5cbbbf81855aae514b25e52a70e41`. Resize-only derivative `Toonville_Mechanic_Room_Reverse_1920x1080.png`, SHA-256 `8a8b2ff7afee77df76866626a1573602542528319101a9d3c130ef94e8141285`.
- Both originals verified byte-identical; derivatives Lanczos resized without crop, with negligible aspect ratio adjustment. Cumulative backup `Toonville_Approved_Asset_Backup_Mechanic_Room.zip` verified (53 entries), includes both originals, derivatives and `Mechanic_Room_Approval_Record.json`. Image binaries not uploaded to GitHub.


## 2026-12-03 — Cafeteria visual development

**Crystal Tower cafeteria — forward establishing view, user-approved 2026-12-03:** Located directly below the control room and above the public tower. Approved exact visual reference: curved royal spacecraft arches, cloud-white crystal-alloy architectural surfaces, recessed navy and deep teal, royal-gold edging, curved violet/navy upholstered booths and dining tables, freestanding tables and seats, open central aisle, integrated curved serving counter at the far end, warm overhead architectural lighting, violet accent illumination, glossy reflective flooring and gold inlays. Empty quiet interior; no people, command equipment, or machinery functions. Proposed palette from the approved prompt: cloud white #DEE7E8, navy #09102E, deep teal #084558, gold #CEAF81, violet #5251B9, warm white #FDF9EC. The image adds decorative planters and diamond motifs, more prominent gold/violet illumination and marbled textures; these are accepted as depicted in this exact image, not new insignia, plant species or general design mandates. Dimensions, occupants, access permissions, food preparation technology and story use remain TBD. Reverse angle is pending separate full prompt and go-ahead. Preserve the original; no retroactive edits.

- Original `a_highly_detailed_animated_1990s_style_cel_shaded.png`, archived byte-identically as `Toonville_Cafeteria_Forward_APPROVED.png`, 1672×941 RGB PNG, SHA-256 `080527412dd1cf47292ca9286b1402bb56043436bff6b1e58a6c7a447ad3d886`.
- Production derivative `Toonville_Cafeteria_Forward_1920x1080.png`, SHA-256 `161b9e8353ece2f476f3d11a15d887d686b3e90a46505c42171f8fc81cdd0502`, Lanczos resize only, no crop, negligible aspect adjustment.
- Verified cumulative backup `Toonville_Approved_Asset_Backup_Cafeteria.zip` (56 entries, 85,605,950 bytes) includes the approved original, production derivative and `Cafeteria_Approval_Record.json`. Image binaries archived locally, not uploaded to GitHub.


## 2026-12-03 — Cafeteria reverse approval

**Crystal Tower cafeteria — reverse establishing view, user-approved 2026-12-03:** Exact reverse artwork approved after continuity inspection. Camera faces away from the serving counter toward the opposite end of the same cafeteria. The royal spacecraft arches, warm white and violet illumination, suspended ring and crystal, glossy gold-inlaid floor, violet/navy booths, teal chairs, tables and planters are visually consistent. Exact furniture positions and reverse geometry are not fully verifiable. Previously unseen end wall includes decorative arched recesses; no entrance, access mechanism or function is established. Occupants, dimensions and plot use remain TBD. Both camera references are immutable. No new story events.

- Original `a_highly_detailed_90s_style_cel_shaded_anime_inte.png`, archived byte-identically as `Toonville_Cafeteria_Reverse_APPROVED.png`, 1672×941 RGB PNG, SHA-256 `518fad4b2221c64b804ed2b3d8f18593eb22957fccdb7aa6357274d7904ee2f4`.
- Production derivative `Toonville_Cafeteria_Reverse_1920x1080.png`, Lanczos resize only without cropping, SHA-256 `e0f64d48fc8bceee861d67968f418145670925fb0d72080e0315b90cf99f7e03`.
- Forward plate reverified unchanged, SHA-256 `080527412dd1cf47292ca9286b1402bb56043436bff6b1e58a6c7a447ad3d886`. Verified cumulative archive `Toonville_Approved_Asset_Backup_Cafeteria_Complete.zip` (59 entries, 91,675,331 bytes) includes both approved views, production derivatives and `Cafeteria_Reverse_Approval_Record.json`. PNG binaries not uploaded to GitHub.


## 2026-12-04 — Public concourse visual development

**Crystal Tower public concourse — forward establishing view, user-approved 2026-12-04:** The exact approved artwork establishes a general public-floor aesthetic, not a specific floor number or room function. Empty quiet night interior, repeated cloud-white royal spacecraft arches, recessed navy, gold edging, ice-blue decorative crystal columns and suspended crystal lighting rings, violet accents, planters, polished gold-inlaid reflective flooring and an open central walkway. Proposed architectural palette remains cloud white #DEE7E8, navy #09102E, gold #CEAF81, ice-blue crystals #76C1EF, primary ice-blue illumination #6CB5D8 and violet #5251B9. Crystal housings resemble private machinery but are only decorative public architecture; no new technical function or knowledge of the ship is established. Planters and rings are accepted as depicted, without new species or functional canon. Floor number, dimensions, access, occupants, connections and plot use remain TBD. Preserve the exact approved source. Reverse angle pending separate full prompt and go-ahead.

- Original `crystal_tower_concourse.png`, byte-identical approved archive `Toonville_Public_Concourse_Forward_APPROVED.png`, 1672×941 RGB PNG, SHA-256 `615c32ceb37499acb0a14fe7e25ec3ffd6f589e5c41397b488ba50939ccf5fd4`.
- Production derivative `Toonville_Public_Concourse_Forward_1920x1080.png`, Lanczos resize only without cropping, SHA-256 `80dd6adb4245b3c63f605c0fb5209189e922e153d81d2ca1bce0aaf2129bd73c`.
- Verified cumulative backup `Toonville_Approved_Asset_Backup_Public_Concourse.zip` (62 entries, 97,667,866 bytes), with `Public_Concourse_Approval_Record.json`. PNG binaries not uploaded to GitHub.


## 2026-12-04 — Public concourse reverse approval

**Crystal Tower public concourse — reverse establishing view, user-approved 2026-12-04:** Exact reverse artwork approved. Repeating cloud-white arches, navy recesses, gold edging, decorative ice-blue crystalline columns, suspended rings, planters, reflective floor inlays and open central walkway remain visually consistent with the forward view. Exact reverse geometry and physical placement are not independently verified. The newly visible end wall contains three decorative diamond recesses; no new entrances, machinery function or access mechanisms are established. The tower's concealed spacecraft identity remains unknown to the public. Floor number, dimensions, occupants, access and plot use remain TBD. Both approved originals remain immutable.

- Original `reverse_view_of_the_crystal_tower_concourse.png`, byte-identical archive `Toonville_Public_Concourse_Reverse_APPROVED.png`, 1672×941 RGB PNG, SHA-256 `0806ca16ccaf9fb777bfc2bd0c483971d0df300289bbf28b4adebfe28c9f1ee9`.
- Production derivative `Toonville_Public_Concourse_Reverse_1920x1080.png`, Lanczos resize only without crop, SHA-256 `a3496a02d3e02fb7937101660ed4bde5562708bd07d6c8ba4ecba61f39a9eec2`.
- Forward original reverified unchanged, SHA-256 `615c32ceb37499acb0a14fe7e25ec3ffd6f589e5c41397b488ba50939ccf5fd4`. Verified cumulative archive `Toonville_Approved_Asset_Backup_Public_Concourse_Complete.zip` (65 entries, 103391585 bytes), includes both views, production derivatives and `Public_Concourse_Reverse_Approval_Record.json`. PNG binaries not uploaded to GitHub.


## 2026-12-04 — Ground-floor entrance visual development

**Crystal Tower ground-floor main entrance — forward establishing view, user-approved 2026-12-04:** Exact approved visual reference shows an empty public lobby looking toward closed gold-framed glazed entrance doors, with cloud-white and navy arches, gold edging, ice-blue crystal columns and suspended crystal ring, violet diamond recesses, decorative planters, and polished reflective floor with gold inlays. Established public architectural palette and concealed spacecraft identity remain intact. Stronger violet lighting and visible city skyline are approved as depicted; exact exterior alignment, door operation, dimensions and access beyond the lobby remain TBD. The staff-only back corridor and key-card-operated hidden lift stop behind a plain wall panel remain concealed as previously established; no changes to their canon or new connections. Do not infer the relationship between the main entrance and the designated entrance hangars from this image. No new plot or occupants. Preserve original; reverse view requires separate full prompt and authorization.

- Source `a_highly_detailed_cinematic_90s_style_anime_sci_f.png`, byte-identical archive `Toonville_Ground_Floor_Entrance_Forward_APPROVED.png`, 1672×941 PNG, SHA-256 `61010b2718dd3ee52026f33bc21d35c93eb0c26d754ef97738ad9d1c6174952e`.
- Production derivative `Toonville_Ground_Floor_Entrance_Forward_1920x1080.png`, Lanczos resize only without crop, SHA-256 `c1b01c7bf0c60c8fa1de7d50a62c5d2941bf4ff44bbc85b365028b304a4766cb`.
- Verified cumulative backup `Toonville_Approved_Asset_Backup_Ground_Floor_Entrance.zip` (68 entries, 109612413 bytes), includes original, derivative and `Ground_Floor_Entrance_Approval_Record.json`. PNG binaries not uploaded to GitHub.


## 2026-12-04 — Ground-floor entrance reverse approval

**Crystal Tower ground-floor main entrance — reverse establishing view, user-approved 2026-12-04:** Exact reverse artwork approved. Camera faces inward from the public entrance, with glazed doors behind the camera. Cloud-white and navy arches, gold edging, decorative ice-blue columns, suspended crystal and ring fixture, violet wall recesses, planters and reflective circular floor inlay remain visually consistent. Exact reverse geometry is not independently verified; newly visible decorative end wall and stronger violet illumination are accepted as depicted, not new access mechanisms or connections. Staff-only back corridor, concealed key-card lift and restricted basement remain out of view. No new lore, occupants, dimensions or floor connections. Both approved originals remain immutable.

- Source `a_highly_detailed_crisp_cel_shaded_retro_anime_sc.png`, byte-identical archive `Toonville_Ground_Floor_Entrance_Reverse_APPROVED.png`, 1672×941 PNG, SHA-256 `e4d99e2206d6959559a73d64b4f9319a62982ab95ccb029000fd45a4c11fa5ed`.
- Production derivative `Toonville_Ground_Floor_Entrance_Reverse_1920x1080.png`, Lanczos resize only without crop, slight aspect-ratio adjustment, SHA-256 `bdca9011de5ff69896ca68c74606be9d11e529c56e0ef5b2511240b906d774eb`.
- Forward original reverified unchanged, SHA-256 `61010b2718dd3ee52026f33bc21d35c93eb0c26d754ef97738ad9d1c6174952e`. Verified cumulative archive `Toonville_Approved_Asset_Backup_Ground_Floor_Entrance_Complete.zip` (71 entries, 115660625 bytes), includes both camera views, derivatives and `Ground_Floor_Entrance_Reverse_Approval_Record.json`. PNG binaries not uploaded to GitHub.

## 2026-12-04 — Staff-only back corridor forward approval

- [x] Forward establishing view user-approved as visual canon; immutable original and 1920×1080 derivative saved and verified, as documented in README.md.
- [x] Incremental 3-entry backup verified; prior 71-entry cumulative archive unavailable, so no cumulative archive claimed.
- [x] Reverse establishing view: separately authorized and approved 2026-12-04. Maintain the same fixtures, wall panels, palette and reflective floor. Do not establish additional access points, lift hardware or exact dimensions.
- [ ] Complete corridor location scale, main-light and reactive-state details where still TBD, with user approval. Keep hidden key-card lift canon unchanged.

## 2026-12-04 — Staff-only back corridor reverse approval

- [x] Reverse establishing view user-approved; both original camera references locked, forward original checksum reverified.
- [x] Both 1920×1080 derivatives and six-entry combined corridor backup verified; earlier cumulative backup unavailable.
- [ ] Remaining corridor scale, exact light and reactive-state specifications TBD; newly visible double doors are approved visually only, not as a new connection.
- [x] Medical wing forward establishing view: separately authorized and user-approved 2026-12-04; see record below.

## 2026-12-04 — Medical wing forward approval

- [x] Forward establishing view separately authorized, generated and user-approved; immutable original and 1920×1080 derivative saved and verified.
- [x] Representative main surgical lamp colour sampled from approved source: `#FDF5E1`.
- [x] Image-specific discrepancies recorded in README.md; written four-table/four-lamp/four-bench/four-monitor/four-cell layout and ceiling-light rule remain authoritative.
- [x] Nine-entry combined corridor and medical wing backup verified; prior 71-entry archive unavailable.
- [x] Reverse establishing view, separately authorized and user-approved 2026-12-04; see record below.
- [ ] Final location continuity and scale review.

## 2026-12-04 — Medical wing reverse approval

- [x] Reverse establishing view separately authorized, generated and user-approved; both originals locked and forward checksum reverified.
- [x] 1920×1080 derivative and 12-entry combined corridor/medical-wing backup verified.
- [x] Visual continuity inspection completed; image-specific exceptions documented in README.md. Exact reverse geometry and dimensional scale remain unverified.
- [ ] Final architectural scale/continuity review as required by the location checklist; preserve written layout and both approved plates.
- [ ] Next: review Crystal Tower remaining location/reference gaps before declaring the complete backdrop ready; no new generation without a full prompt and separate authorization.

## 2026-12-04 — Opening location clarification

- [x] User confirmed that the opening begins in the existing Lebensborn containment chamber (pod room) on the lowest floor. Opening beats 1 and 2 use the same room, not a separate orphanage establishing room.
- [ ] Next: prepare additional canon-compliant containment chamber references, preserving the approved originals and written eight-pod layout, Wave's third pod on the right, lighting, dimensions, doors, gallery and lift placement. Show the full prompt and obtain separate authorization before any generation.
- [ ] Remaining Lebensborn areas and connections are still TBD; no existing location is removed and no new room is established by this clarification.

## 2026-12-04 — Lebensborn pod room forward approval

- [x] Additional clean forward establishing view separately authorized, generated and user-approved. Eight pods, eight round ceiling lights and eight violet strips visually verified.
- [x] Original immutable, 1920×1080 resize-only derivative and 15-entry combined archive verified; all prior 12 archive entries unchanged.
- [x] Image-specific exceptions recorded: lift-like door on back-facing wall, simplified apparently empty controller dock, heavier environment outlines and unverified dimensional scale. Written layout and corrected docking reference remain authoritative.
- [x] Reverse establishing reference separately authorized and user-approved 2026-12-04; see record below.
- [ ] Observation gallery viewpoint, dedicated lift and door references, correct third-pod Wave reference, hidden exit corridor, scale and final backdrop review remain pending.

## 2026-12-04 — Lebensborn pod room reverse approval

- [x] Reverse establishing reference separately authorized, generated and user-approved; exact original locked, 1920×1080 resize-only derivative saved, combined 18-entry backup verified; all 15 prior entries unchanged.
- [x] Gallery and front entrance visually established in reverse view; image-specific exceptions documented in README.md. Written lighting, geometry and equipment rules remain authoritative.
- [x] Observation gallery viewpoint separately authorized and user-approved 2026-12-04; see record below. Elevation verification remains outstanding.
- [x] Dedicated correct lift placement reference user-approved; see correction record below.
- [ ] Entrance-door references, correct third-pod Wave reference, hidden exit corridor, scale and final backdrop review remain pending. No existing artwork to be altered.

## 2026-12-04 — Medical observation gallery approval

- [x] Gallery viewpoint separately authorized, generated and user-approved; exact original locked, 1920×1080 resize-only derivative saved, combined 21-entry backup verified; all 18 prior entries unchanged.
- [x] Eight pods and eight ceiling lights visually verified; glass railing visible. Perspective/elevation, incorrectly positioned lift-like door, simplified controller dock and scale exceptions documented in README.md. Written layout remains authoritative.
- [x] Dedicated lift placement artwork and correction user-approved 2026-12-04; see record below.
- [ ] Lift interior, medical wing connecting corridor, concealed ground-floor stop, containment entrance doors, hidden exit corridor, correct third-pod Wave reference, scale/elevation verification and final backdrop review remain pending.

## 2026-12-04 — Main lift entrance correction approval

- [x] Initial oblique image approved but failed placement QC; preserved unchanged.
- [x] Corrected image approved; right-side-wall placement and sealed back wall visually pass. Preferred lift-placement reference established. Five right-side recessed fixtures and unverified measured scale/controller opposition remain documented exceptions; written eight-light rule authoritative.
- [x] Both versions archived; 27-entry combined archive verified, prior 24 entries unchanged.
- [x] Main lift interior separately authorized and user-approved 2026-12-04; see record below.
- [ ] Medical wing connecting corridor, concealed ground-floor lift stop, containment entrance doors, hidden exit corridor, Wave third-pod reference and scale/elevation review still outstanding.
- Process exception: the correction was generated before showing a revised full prompt; result subsequently approved. Future generation/edit requests require full prompt and separate go-ahead.

## 2026-12-04 — Main lift interior approval

- [x] Open-threshold lift interior separately authorized, generated and user-approved; original preserved, 1920×1080 derivative saved, 30-entry archive verified.
- [x] Visible floor finish, metallic wall trim and three white ceiling panels approved as depicted; scale and hardware remain unverified/TBD.
- [x] Medical wing connecting corridor forward and reverse references separately authorized and user-approved 2026-12-04.
- [ ] Concealed ground-floor stop, containment entrance doors, hidden exit corridor, Wave third-pod reference and scale/elevation review remain outstanding.

## 2026-12-04 — Medical wing connecting corridor forward approval

- [x] Forward reference separately authorized, generated and user-approved; immutable original, 1920×1080 resize-only derivative and 33-entry cumulative incremental backup verified.
- [x] Three ceiling lights, floor finish, trim and door frame accepted visually; heavier line work and unverified dimensional/connection geometry documented.
- [x] Reverse reference separately authorized and user-approved 2026-12-04; see record below.
- [ ] Concealed ground-floor lift stop, containment entrance doors, hidden exit corridor, Wave's third-pod reference and final scale/elevation review remain outstanding.

## 2026-12-04 — Medical wing connecting corridor reverse approval

- [x] Reverse establishing reference separately authorized, generated and user-approved. Both camera references locked; forward checksum reverified.
- [x] 1920×1080 resize-only derivative and 36-entry combined archive verified; all 33 prior entries unchanged.
- [x] Concealed ground-floor lift side-wall placement confirmed by user 2026-12-04: right wall from forward camera direction; exact bay and hardware remain TBD.
- [x] Concealed ground-floor lift closed-panel reference separately authorized and user-approved 2026-12-04.
- [ ] Containment entrance doors, hidden exit corridor, Wave third-pod reference, final scale/elevation review remain outstanding.

## 2026-12-04 — Concealed lift placement approval

- [x] The user confirmed on 2026-12-04 that the concealed ground-floor lift is behind a plain panel on the right side wall of the staff-only back corridor, viewed from the approved forward camera direction toward the decorative crystal end wall (left side in the reverse view). Exact panel bay, dimensions, construction and key-card hardware appearance remain TBD. Staff key-card access, no button or indicator light on the public side, and existing lift connections remain unchanged.
- [x] Closed-panel architectural reference approved; no existing images modified.
- [x] Open-state reference separately authorized and user-approved; matched-state continuity still outstanding.

## 2026-12-04 — Concealed lift closed-panel approval

- [x] Closed-panel reference separately authorized, generated and user-approved. Immutable original, 1920×1080 resize-only derivative and 39-entry backup verified; previous 36 entries unchanged.
- [x] Foreground panel bay and open-state reference approved; see open-state record below. Matched transition remains pending.
- [ ] Containment entrance doors, hidden exit corridor, Wave third-pod reference and final scale/elevation review remain pending.

## 2026-12-04 — Concealed lift open-state approval

- [x] Foreground right-wall panel bay expressly authorized; open-state artwork separately authorized and user-approved.
- [x] Original and resize-only production derivative saved; 42-entry archive verified, prior 39 entries byte-identical; closed original hash reverified.
- [ ] Matched closed-to-open transition QC failed (ceiling fixtures, end wall, framing and opening proportions); separate matched open-state plate needed before animation. Preserve both approved originals.
- [x] Containment entrance closed-state reference approved; see record below.
- [x] Open-state entrance artwork approved as standalone reference.
- [ ] Matching open-state plate, hidden exit corridor, Wave third-pod reference and final scale/elevation review remain pending.

## 2026-12-04 — Containment entrance closed-state approval

- [x] Closed-state image separately authorized, generated and user-approved; immutable original, 1920×1080 resize-only derivative and 45-entry backup verified.
- [x] Visual deviations recorded; written corridor lighting, gallery geometry and door specifications remain authoritative.
- [x] Open-state artwork separately authorized and user-approved; matched-state and clean-background QC failed, see record below.
- [ ] Hidden exit corridor, Wave third-pod reference, concealed lift matched transition and final scale/elevation review remain outstanding.

## 2026-12-04 — Containment entrance open-state approval

- [x] Open-state artwork separately authorized, generated and user-approved; original, resize-only derivative and 48-entry archive verified. All previous 45 entries unchanged.
- [ ] Matched-state and clean-background gate failed: altered gallery, doorway, pod architecture and grates, visible occupants. Separate clean matched open-state plate required before animation; preserve approved originals.
- [x] Hidden exit corridor forward reference separately authorized and user-approved 2026-12-04; see record below.
- [x] Reverse corridor reference approved.
- [ ] Hidden exit open-state as needed (destination confirmed; exterior design TBD), Wave third-pod reference, concealed lift matched transition, final scale/elevation review remain outstanding.

## 2026-12-04 — Hidden exit corridor forward approval

- [x] Forward establishing reference separately authorized, generated and user-approved; immutable original, 1920×1080 resize-only derivative and 51-entry archive verified. Prior 48 entries byte-identical.
- [x] Six visible ceiling panels, metallic trim and reflective blue tiled floor approved as depicted; warm light and heavy environmental ink exceptions recorded.
- [x] Reverse establishing reference separately authorized and user-approved 2026-12-04; see record below.
- [ ] Hidden exit open state deferred until exterior design and passage geometry are defined; Wave third-pod reference, matched entrance and concealed lift transitions, final scale/elevation review remain outstanding.

## 2026-12-04 — Hidden exit corridor reverse approval

- [x] Reverse establishing reference separately authorized, generated and user-approved; immutable original, 1920×1080 resize-only derivative and 54-entry archive verified; prior 51 entries byte-identical.
- [x] Six ceiling lights and two closed glass panels visually verified; light colour, insufficient reversed gradient, apparent handles, line weight and unverified geometry recorded.
- [x] Hidden exit destination confirmed: outside to an unseen part of the frozen side of Crystal Mountain.
- [ ] Hidden exit open-state reference pending exterior design and passage geometry approval.
- [ ] Wave third-pod reference, matched entrance and concealed lift transitions, final scale/elevation review remain outstanding. Full prompt and separate authorization required for each generation.

## 2026-12-04 — Hidden exit destination

- [x] The user confirmed on 2026-12-04 that this hidden exit from Lebensborn leads outside to an unseen part of Crystal Mountain. The user further confirmed on 2026-12-04 that the exit is on the frozen side of Crystal Mountain, not the lush far side. Exact terrain, exterior appearance, intervening passage geometry and relationship to the two established routes through the mountain remain TBD. This is an exit to the mountain exterior, not confirmation of a third route through the mountain. Existing concealed-panel operation and knowledge limited to staff and Ozzy remain unchanged.
- [ ] Next: define the exterior terrain and visible transition before preparing a full generation prompt. No new artwork authorized.

## 2026-12-04 — Frozen-side exit confirmation

- [x] Hidden mountain exit is on the frozen side, as explicitly confirmed by the user.
- [ ] Establish quiet mountainside side-alley exterior reference near the Diamond District; exact opening and route geometry remain TBD. Full revised prompt and separate authorization required.

## 2026-12-04 — Hidden exit exterior clarification

- [x] User clarified on 2026-12-04 that the Lebensborn hidden exit emerges on the frozen side of Crystal Mountain close to the Diamond District, in a side alley that is not travelled through much. It is secluded within the mountainside urban setting, not a remote frozen wilderness. The supplied Mountainside.png is the visual reference for the surrounding established Diamond District mountainside architecture. The alley itself is not necessarily inaccessible to the public; the concealed entrance and its operation remain known only to staff and Ozzy. Exact alley geometry, exterior opening design and intervening passage geometry remain TBD. The two established routes through the mountain remain unchanged.
- [x] Revised side-alley forward reference generated; see approval and clarification below. Earlier remote wilderness draft not approved.

## 2026-12-04 — Hidden exit alley forward approval and clarification

- [x] User clarified on 2026-12-04 that the secluded side alley near the Diamond District on the frozen side of Crystal Mountain has no houses built into this section of the mountain. This local rule does not remove the established mountainside luxury estates elsewhere. Surrounding building functions remain unspecified. The hidden entrance remains known only to staff and Ozzy. Exact exterior opening and passage geometry remain TBD.
- [x] Forward artwork approval interpreted from user's affirmative response with clarification. Original and 1920×1080 resize-only derivative preserved; 57-entry archive verified, prior 54 unchanged.
- [x] Exterior concealed entrance confirmed within the natural mountain rock face, not the adjoining building.
- [x] Reverse alley establishing reference separately authorized and user-approved; see record below.
- [ ] Exterior exit design and connection geometry, hidden exit open state, Wave third-pod reference, matched transitions and final scale/elevation verification remain pending.

## 2026-12-04 — Exterior rock-face placement confirmation

- [x] The user confirmed on 2026-12-04 that the exterior entrance of the Lebensborn hidden exit is concealed within the natural mountain rock face in the secluded side alley near the Diamond District, on the frozen side of Crystal Mountain, rather than in an adjoining architectural wall. No houses are built into this local section of the cliff. Exact location within the rock face, exterior opening dimensions, camouflage construction, exterior activation method and intervening passage geometry remain TBD. The established interior seamless steel panel and its operation, existing access knowledge limited to staff and Ozzy, and the two established routes through the mountain remain unchanged.
- [x] Reverse reference approved, correct side placement visually checked; exact reverse geometry remains unverified. No new hardware or exact opening location established.

## 2026-12-04 — Hidden exit alley reverse approval

- [x] Reverse reference separately authorized, generated and user-approved. Original and 1920×1080 resize-only derivative preserved; 60-entry archive verified, prior 57 entries unchanged; forward original hash reverified.
- [x] Mountain left, architecture right, concealed entrance and no local cliff houses visually checked; heavier ink, regularly tiled pavement and unverified skyline/reverse geometry documented.
- [ ] Next: define exact concealed opening location, dimensions and construction within natural rock before making a dedicated closed/open state reference. Raise one design question at a time; show full prompt and obtain separate authorization.
- [ ] Exterior activation method, passage connection geometry, Wave third-pod reference, matched door-state transitions and final scale/elevation review remain outstanding.


## 2026-12-04 — Hidden exit exterior design and open-state forward approval

- [x] Exterior sliding natural-rock panel mechanism approved.
- [x] Biometric palm activation approved: localized cobalt-blue (#2F91DB) palm glow, followed by brief natural seam illumination and opening. Seam colour TBD.
- [x] Hybrid passage design and recessed cobalt-blue (#2F91DB) guide lights approved.
- [x] Separate forward open-state exterior reference generated and explicitly user-approved; original and 1920×1080 resize saved, incremental backup verified. Closed forward production checksum reverified. Both closed-state references stay immutable. See README.md for asset names and hashes.
- [ ] Connecting passage and exact opening geometry, including connection to the established interior steel panel.
- [ ] Wave’s third-pod reference.
- [ ] Matched door-state transitions (exterior rock panel and interior panel; previously pending concealed lift/other door transitions remain pending). The new open-state reference differs outside the entrance area and is not pixel-matched; do not substitute it for the closed plate.
- [ ] Final architectural scale/elevation verification.
- [ ] Retain earlier 60-entry and 71-entry backups alongside the separate 4-entry incremental backup; previous archives unavailable for merging here. Full canonical prompt and separate go-ahead required before every new generation or revision.


## 2026-12-04 — Hidden exit connecting passage elevation

- [x] Gradually descending connecting passage without stairs approved.
- [ ] Confirm horizontal alignment, dimensions and connection geometry; prepare and approve connecting passage reference artwork using the full canonical prompt and separate generation authorization.
- [ ] Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain outstanding.


## 2026-12-04 — Hidden exit connecting passage alignment

- [x] Gradually curving and descending connecting passage without stairs approved.
- [ ] Establish passage dimensions and exact connection geometry; prepare full canonical prompt and obtain separate authorization before generating passage references.
- [ ] Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Hidden exit connecting passage width

- [x] Connecting passage width of 2.5 metres approved.
- [ ] Establish ceiling height, remaining dimensions and connection geometry before preparing the full canonical generation prompt and obtaining separate authorization.
- [ ] Connecting passage references, Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Hidden exit connecting passage ceiling height

- [x] Connecting passage ceiling height of 5 metres approved; width remains 2.5 metres.
- [ ] Establish passage length, gradient and exact connection geometry before preparing the full canonical generation prompt and obtaining separate authorization.
- [ ] Connecting passage references, Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Hidden exit connecting passage length and gradient

- [x] Connecting passage length of 100 metres approved.
- [x] Gentle downward slope toward Lebensborn approved; no stairs. Numerical gradient and elevation difference remain TBD, subject to scale verification.
- [ ] Establish floor material and remaining connection geometry; prepare full canonical prompt and obtain separate authorization before generating connecting passage references.
- [ ] Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Hidden exit connecting passage flooring and drainage

- [x] Hybrid flooring: smoothed natural rock, engineered borders and integrated drainage approved.
- [x] Twin continuous edge drains approved.
- [ ] Remaining connection geometry and support details; prepare full canonical prompt and obtain separate authorization before generating passage references.
- [ ] Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Hidden exit recessed structural supports

- [x] Recessed structural supports embedded into natural rock approved.
- [ ] Establish remaining support and connection details, then prepare full canonical prompt and obtain separate authorization for each passage reference generation.
- [ ] Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Hidden exit recessed support spacing

- [x] Recessed structural supports spaced every 10 metres approved.
- [ ] Confirm support material and finish, remaining connection geometry and lighting details; prepare full canonical prompt and obtain separate authorization for each generation.
- [ ] Connecting passage references, Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Hidden exit recessed support material

- [x] Cool blue steel (#4E7498) approved for recessed structural supports spaced every 10 metres.
- [ ] Confirm remaining lighting, finish and connection geometry details; prepare full canonical prompt and obtain separate authorization before each passage reference generation.
- [ ] Connecting passage references, Wave's third-pod reference, matched door-state transitions and final architectural scale/elevation verification remain pending.


## 2026-12-04 — Consolidated hidden exit design questionnaire approval

- [x] All 28 questionnaire responses received, including brushed steel, rock and floor texture, steel borders, concealed drainage slots, conforming supports, constant dim bilateral vertical guide lights, no extra ceiling lights, subtle haze, damp surfaces, occasional non-emissive crystals, rightward curve, gradual rock-to-steel transition, existing interior panel proportions, rightward exterior panel travel, adjacent biometric recognition, cobalt seam glow, concealed technology/security, pedestrian and small-equipment use, no branches or rooms.
- [ ] Deferred by explicit user choice: numerical gradient/elevation, support endpoint placement/count, exterior opening dimensions. Resolve during scale/elevation verification; do not guess dimensions.
- [ ] Prepare full canonical prompts and obtain separate authorization for each connecting passage forward/reverse, rock-to-steel junction, biometric activation and illuminated seam reference. Existing plates remain locked. Matched exterior and interior door-state transitions require independent continuity checks and preservation of pixels outside edit masks.
- [ ] Wave third-pod reference, previously outstanding matched concealed lift/other door transitions, layout/elevation sheet and final architectural scale verification, backups and repository synchronization remain pending.
- [ ] Group remaining related design questions together as requested by user; do not treat proposed details as canon without approval.


## 2026-12-04 — Connecting passage forward establishing reference approved

- [x] Forward connecting passage reference generated and explicitly user-approved; immutable original, 1920×1080 production derivative, approval JSON and seven-entry incremental archive saved and verified. Four prior entries byte-identical. See README.md for checksums and visual exceptions.
- [ ] Reverse connecting passage reference: prepare complete current style prompt and obtain separate user authorization; preserve reverse orientation, ascending toward exterior with leftward curvature, matching materials. Exact reverse geometry requires verification.
- [ ] Rock-to-steel junction, biometric activation, illuminated seam and matched exterior/interior door states; Wave third-pod reference and other outstanding matched transitions; layout/elevation and final scale verification.
- [ ] Numerical gradient, endpoint support placement and exterior opening dimensions remain deferred as approved. Keep earlier 60-entry and 71-entry backups separate; no locked plate alteration.


## 2026-12-04 — Connecting passage reverse establishing reference approved

- [x] Reverse connecting passage reference generated and explicitly user-approved; original and 1920×1080 production derivative, approval JSON and ten-entry incremental backup saved and verified. Seven prior entries byte-identical; forward original SHA-256 reverified. See README.md for checksums and image-specific exceptions.
- [ ] Rock-to-steel junction reference next; prepare complete current style prompt and obtain separate authorization. Match established gradual transition and concealed interior steel panel without inventing its dimensions or altering existing plates.
- [ ] Biometric activation, illuminated seam, matched exterior/interior door states, Wave third-pod reference and other outstanding matched transitions; layout/elevation and final scale verification remain pending.
- [ ] Numerical gradient, endpoint support placement and exterior opening dimensions remain deferred as approved. Earlier 60-entry and 71-entry backups remain separate.


## 2026-12-04 — Rock-to-steel transition reference approved

- [x] Separate rock-to-steel junction reference generated and explicitly approved; original, 1920×1080 production derivative, approval JSON and 13-entry incremental archive saved and verified. All ten prior entries byte-identical; forward and reverse connecting passage original checksums reverified. See README.md for recorded visual exceptions.
- [ ] Biometric activation reference next: complete canonical prompt with applicable character blocks if any, correct anatomical placement and separate user authorization. Use approved exterior reference as required, respecting plate lock; no implied new character, hardware, or pose canon.
- [ ] Illuminated seam reference, matched exterior and interior door states, Wave third-pod reference, other pending matched transitions, passage layout/elevation and final architectural scale verification remain outstanding.
- [ ] Numerical gradient, endpoint support placement and exterior opening dimensions remain deferred as approved. Earlier 60-entry and 71-entry archives remain separate.


## 2026-12-04 — Biometric activation close-up reference approval

- [x] User approved final blended-tattoo activation close-up as an individual reference. Original, 1920×1080 resize, approval JSON and 16-entry incremental archive saved and verified; 13 earlier entries byte-identical.
- [ ] Tattoo exception documented: double-stroke appearance and slightly dorsal placement; not a replacement character sheet or verified plate-locked keyframe. Future production artwork must satisfy written single-stroke and left-web placement rules.
- [ ] Illuminated seam reference next; use complete current style prompt and separate authorization. Maintain locked exterior plates, do not invent seam geometry or dimensions.
- [ ] Matched exterior/interior door states, Wave third-pod reference, other pending matched transitions, passage layout/elevation and final architectural scale verification remain outstanding. Retain earlier 60-entry and 71-entry backups separately.


## 2026-12-04 — Illuminated rock seam reference approval

- [x] Separate illuminated seam reference generated and explicitly approved; original, 1920×1080 resize, approval JSON and 19-entry incremental backup saved and verified. All 16 prior entries byte-identical. Closed forward production plate SHA-256 reverified.
- [ ] Matched exterior door-state transitions next: verify closed plate and define a localized entrance/illumination mask; preserve the original and all pixels outside authorized changes, with separate authorization for any new generation or revision. Approved seam and open artwork are visual references, not matched frames. Exact opening dimensions remain deferred pending scale verification.
- [ ] Matched interior door states, Wave third-pod reference, other pending matched transitions, passage layout/elevation and final architectural scale verification remain outstanding. Retain earlier 60-entry and 71-entry backups separately.


## 2026-12-04 — Second illuminated seam visual reference approval

- [x] Exact user-approved generated image archived as an individual reference; original, 1920×1080 resize, approval JSON and 22-entry incremental archive verified, all 19 prior entries byte-identical.
- [ ] Matched seam revision FAILED: image-generation tool regenerated scene instead of authorized non-generative composite; 99.9298% of left 60% pixels differ. Original locked plate checksum unchanged. Correct via separately authorized non-generative local compositing, verify zero changes outside the approved edit envelope and obtain result approval. Do not regenerate the scene.
- [ ] Matched partially and fully open exterior states, matched interior door states, Wave third-pod reference, other pending transitions, passage layout/elevation and final scale verification remain pending. Retain earlier 60-entry and 71-entry backups separately.


## 2026-12-04 — Pixel-locked illuminated seam state approved

- [x] Corrected prior matched-state failure using non-generative localized compositing. User explicitly approved exact 1920×1080 output; zero pixels changed outside the authorized envelope; original closed plate checksum unchanged; actual changed-pixel mask verified.
- [x] Approved PNG, both masks, original verification report and updated approval record archived in 27-entry incremental backup; all previous 22 entries byte-identical.
- [ ] Matched partial and fully open exterior door states next. Verify rigid panel movement to viewer's right and account for the large crystal without disappearance; exact panel dimensions, attachment and travel geometry remain TBD. Establish a physically coherent motion layout and obtain separate authorization for each edit/revision; preserve locked source and zero changes outside authorized mask. Do not regenerate locked scene.
- [ ] Matched interior door states, Wave third-pod reference, other pending transitions, passage layout/elevation and final scale verification remain pending. Keep earlier 60-entry and 71-entry backups separate.


## 2026-12-04 — Exterior rock panel motion layout approved

- [x] Rigid rightward panel travel, attached crystal, concealed storage recess, stationary rock occlusion and gradual seam-light fade approved.
- [ ] EXT_03 (25% open) first: prepare full canonical background-only revision prompt and obtain separate authorization; use non-generative compositing, not regeneration of a locked scene. Verify mask and rigid travel continuity. Then separately authorize EXT_04 (50%), EXT_05 (75%) and EXT_06 (100%).
- [ ] Exact physical clearance and scale remain unverified. Matched interior states, Wave third-pod reference, other outstanding transitions, layout/elevation, scale verification and backups remain pending.


## 2026-12-04 — EXT_03 matched 25% open frame approved

- [x] EXT_03 user-approved and locked; source hashes, changed-pixel mask and zero changes outside authorized envelope independently reverified. Original closed and illuminated seam states unchanged.
- [x] Approved PNG, reusable layers, compositing method, verification and approval reports archived; 38-entry incremental backup integrity verified, prior 27 entries byte-identical. Retain earlier 60-entry and 71-entry backups separately.
- [ ] EXT_04 (50% open) next: reuse the exact approved EXT_03 source layers and proposed motion model; prepare complete canonical prompt, obtain separate authorization, use non-generative compositing only, verify zero changed pixels outside mask and visual continuity, and obtain result approval. EXT_05 (75%) and EXT_06 (100%) follow with separate gates.
- [ ] Perspective travel, threshold and recess clearance, exact physical dimensions and support/guide-light geometry remain unverified. Matched interior states, Wave third-pod reference, other pending transitions, layout/elevation and final scale verification remain pending.


## 2026-12-04 — EXT_04 matched 50% open frame approved

- [x] EXT_04 user-approved and locked; source hashes, changed-pixel mask and zero changes outside authorized envelope reverified. Existing locked states unchanged.
- [x] Approved PNG, layer comparison and verification records archived in 48-entry incremental backup; all 38 previous entries byte-identical. Keep earlier 60-entry and 71-entry backups separately.
- [ ] EXT_05 (75% open) next: directly load the verified reusable panel/crystal, passage underlay, stationary occlusion and masks rather than reconstructing them. Use approved EXT_04 underlay for continuity from the latest frame, explicitly disclose the EXT_03 underlay difference, and derive emission from the original unfaded EXT_03 source layer. Prepare full canonical prompt and obtain separate go-ahead before non-generative compositing. Verify zero changed pixels outside the envelope and visual continuity; obtain result approval. EXT_06 follows separately.
- [ ] Exact physical travel, crystal occlusion and recess clearance remain unverified. Matched interior states, Wave third-pod reference, other outstanding transitions, layout/elevation and final scale verification remain pending.


## 2026-12-04 — EXT_05 matched 75% open frame approved

- [x] EXT_05 user-approved and locked; source/output hashes, exact changed-pixel mask and zero changes outside authorized envelope independently reverified. Original locked plate and preceding states unchanged.
- [x] Approved PNG, approval/verification records, compositing method and new masks archived in verified 54-entry incremental backup; all previous 48 entries byte-identical. Retain earlier 60-entry and 71-entry backups separately.
- [ ] EXT_06 (100% open) next: prepare complete canonical background-only prompt and obtain separate go-ahead. Directly reuse the verified EXT_04 layers as in EXT_05, continue same motion model, turn temporary seam emission off while retaining permanent guide lights, and verify full passage exposure without residual panel intrusion or unauthorized pixel changes. No new image generation. Obtain final visual approval; disclose any geometry or layer limitations rather than silently revise.
- [ ] Exact physical travel, recess clearance, threshold and guide-light geometry remain unverified. Matched interior states, Wave third-pod reference, other outstanding transitions, layout/elevation and final scale verification remain pending.


## 2026-12-04 — EXT_06 Revision 01 approved; exterior opening still sequence complete

- [x] Corrected endpoint and fully open frame approved, including documented visual exceptions. Original failed endpoint is not canon.
- [x] Independently verified zero aperture overlap, zero unauthorized RGB changes, source and earlier frame checksums and exact changed-pixel mask.
- [x] All six approved frames, reusable source layers, masks, reports, corrected compositing method and ordered manifest archived in 62-entry verified incremental backup. All prior 54 entries byte-identical. Keep separate earlier 60-entry and 71-entry archives.
- [ ] Next: matched interior concealed steel door states; verify existing approved corridor/door references and establish authorized edit mask and motion direction before any compositing. Show full canonical prompt and obtain separate go-ahead for each revision; lock approved artwork and reverify outside-mask pixels.
- [ ] Physical scale/elevation, threshold and recess clearance, guide-light geometry, animation timing, Wave third-pod reference and remaining concealed lift transitions remain pending. Earlier exterior percentages are sequence milestones rather than exact fractions of the corrected endpoint.


## 2026-12-04 — Interior steel door motion layout and authorized envelope approved

- [x] Motion layout, outer envelope and verified forward production plate recorded; reverse JPEG visual reference recovered, original reverse PNG still pending recovery. 67-entry incremental archive verified; prior 62 entries byte-identical.
- [ ] INT_01 closed locked base; INT_02/03/04/05 proposed 25/50/75/100% matched states. Before compositing INT_02, prepare complete current canonical prompt, obtain separate go-ahead, define physically plausible aperture wholly on far wall, calculate projected full-clearance endpoint first, and derive intermediate positions. Use outward-facing reverse connecting passage reference as proposed underlay, not the closed passage-facing rock-to-steel endpoint. Preserve fixed surroundings and no illumination. Verify zero outside-envelope changes and protected ceiling/trim, report geometry and source limitations, and obtain result approval. Do not regenerate locked plate.
- [ ] Exact physical dimensions, threshold, recess clearance and reverse junction remain unverified. Reverse-side matched states, Wave third-pod reference, other outstanding transitions, scale/elevation and timing remain pending.


## 2026-12-04 — INT_02 Revision 01 approved

- [x] Corrected 25% interior opening approved, original failed test superseded. Source/layer hashes, exact reconstruction, outside-envelope and outside-aperture pixel lock, and 140 px full-clearance endpoint independently verified.
- [x] Approved PNG, exact reusable layers, masks, method and verification/approval records archived in 77-entry incremental backup; all prior 67 entries byte-identical. Retain separate earlier archives.
- [ ] INT_03 (50%) next: full canonical background-only prompt and separate go-ahead required. Directly reuse INT_02 Revision 01 approved layers and fixed aperture; translate the single slab rightward 70 projected pixels, clip behind stationary wall. Preserve the exact underlay, surrounding walls, ceiling, floor and reflections. Verify zero changed pixels outside aperture/envelope, exact source hashes, and result approval. INT_04 (105 px, 75%) and INT_05 (140 px, fully open) follow with separate approvals.
- [ ] Physical dimensions, recess clearance, threshold and reverse junction remain unverified. Reverse-side matched states, Wave third-pod reference, remaining transitions, scale/elevation and timing remain pending.


## 2026-12-04 — INT_03 50% open approved

- [x] INT_03 approved and locked; exact reconstruction, source hashes, zero outside-aperture/envelope/floor changes and full-clearance endpoint independently verified.
- [x] Approved PNG, approval/verification records, mask, method and detail crop archived in verified 83-entry incremental backup; all prior 77 entries byte-identical. Retain separate earlier archives.
- [ ] INT_04 (75%) next: prepare full canonical background-only prompt and obtain separate go-ahead. Directly reuse exact INT_02 Revision 01 layers; translate rigid slab rightward 105 projected pixels, revealing 21,525 aperture pixels. Preserve fixed aperture, underlay, stationary wall, ceiling, floor and reflections. Verify zero outside-aperture/envelope changes, exact source hashes and result approval. INT_05 (140 px, fully open) follows separately.
- [ ] Physical dimensions, threshold alignment, recess clearance, reverse junction, reverse-side matched states, Wave third-pod reference, remaining transitions, scale/elevation and timing remain pending.


## 2026-12-04 — INT_04 Revision 01 approved

- [x] Earlier mismatched underlay draft rejected; 12 source PNGs recovered byte-identically. Corrected 75% state explicitly approved and locked; 105 px travel, 21,525 visible passage pixels, 7,175 panel overlap, zero changes outside aperture/envelope.
- [x] 19-entry recovered interior backup verified, including approved frame and records. Earlier 83-entry full archive not recovered; do not claim it was merged.
- [ ] INT_05 fully open: show complete canonical background-only prompt and get separate go-ahead. Verify recovered layers and prior approved frame hashes; translate rigid slab 140 projected pixels to the right, clip behind fixed stationary wall; expose all 28,700 aperture pixels with zero panel overlap. Verify unchanged previously exposed passage, zero outside-aperture/envelope changes and unchanged floor/ceiling. Final frame requires explicit result approval before archiving complete five-state corridor-facing sequence.
- [ ] Physical dimensions, threshold alignment, recess clearance, reverse junction, reverse-side states, Wave third-pod reference, other transitions and animation timing remain pending.


## 2026-12-04 — INT_05 approved; corridor-facing sequence complete

- [x] All five corridor-facing interior states approved, exact hashes verified in archive. INT_05 full opening verified at 140 px, 28,700 exposed pixels and no remaining panel overlap; surrounding plate unchanged.
- [x] Corrected manifest v2 INT_02 exposed count to 7,175; all approved artwork and prior archive entries unchanged. 27-entry recovered interior sequence backup verified.
- [ ] Next: passage-facing reverse-side motion layout and authorized aperture/envelope approval; then complete canonical prompts and separate go-aheads for matched states. Use recovered checksum-identical rock-to-steel production plate; reverse corridor JPEG remains visual reference only, not original approved PNG. Reverse door travels left, reveals opening from right; no new lights or visible hardware. Physical geometry and registration remain unverified. Do not treat proposed layout as canon until user approves.


## 2026-12-04 — Reverse door layout approved; REV_01 locked

- [x] Approved layout mapped to fixed 84x123 projected-pixel aperture, viewer-left travel; exact closed plate retained, mask and approval record saved in verified separate five-entry archive.
- [ ] REV_02 (25%): prepare full canonical edit prompt and get separate go-ahead. Extract rigid panel, stationary occlusion and register corridor JPEG underlay once, with provisional aspect-preserving crop; translate 21 px left; expose 2,583 px on right. Verify zero changes outside aperture, preserve floor/ceiling and no new illumination. Obtain explicit result approval before locking layers.
- [ ] REV_03/04/05: reuse exact approved REV_02 layers, translations 42/63/84 px left. Separate authorization and result approval for each. Physical junction, scale and recess remain unverified.


## 2026-12-04 — REV_02 and REV_03 approved

- [x] 25% and 50% reverse-side states approved, frozen JPEG underlay approved, exact prior frame reconstructions and source hashes verified; no outside-aperture or foreground floor changes. Prior exposed corridor pixels unchanged.
- [x] Consolidated 23-entry reverse-side archive verified, previous entries retained byte-identically; approval records saved. REV_03 self-referential report hash corrected in approval metadata only.
- [ ] REV_04 next: full canonical background-only prompt and separate go-ahead; reuse exact approved REV_02 layers, shift left 63 projected px, expose 7,749 pixels with 2,583 panel overlap, preserve prior revealed corridor and every outside-aperture pixel. Verify exact prior states and result approval.
- [ ] REV_05: 84 px left, 10,332 exposed pixels, zero overlap; separate prompt authorization and result approval, then archive complete reverse sequence. Physical geometry and timing remain unverified.


## 2026-12-04 — REV_04 approved

- [x] 75% reverse-side state approved, exact layers and earlier states verified, all protected pixels unchanged. Verified 29-entry archive retains all 23 prior entries byte-identically.
- [ ] REV_05: show complete canonical background-only prompt and get separate authorization. Reuse exact approved REV_02 layers, translate panel 84 projected px left; expose all 10,332 aperture pixels, zero overlap. Verify prior states, source hashes, unchanged previously exposed corridor pixels, zero outside-aperture and foreground floor changes. Explicit result approval before locking and archiving complete five-state reverse sequence.
- [ ] Previously documented physical geometry and timing limitations remain; continue to next outstanding checklist item after sequence approval.


## 2026-12-04 — REV_05 approved; reverse-side sequence complete

- [x] All five reverse states approved and locked; exact source hashes, frame reconstructions, full clearance, zero outside-aperture/floor changes and unchanged previously exposed pixels verified.
- [x] 36-entry consolidated reverse archive verified; all 29 previous entries byte-identical; manifest and final approval record saved. Exterior and corridor-facing archives remain separate.
- [ ] Next visual reference: Wave frozen in the canonical third pod on the right, counted from the doorway toward the sealed back wall. Inspect/recover exact approved clean containment chamber plate and character references first. Preserve plate lock; full canonical character/compositing prompt and separate user authorization before artwork creation, then result approval. Other seven test subjects remain featureless silhouettes; do not invent identities.
- [ ] Remaining matched concealed lift and other door transitions, architectural scale/elevation, physical clearances, and animation timing remain pending.


## 2026-12-04 — Wave cryogenic stasis character element approved

- [x] Exact clean chamber plate recovered; isolated Wave source approved and archived.
- [ ] Next: prepare full canonical prompt for localized non-generative chroma key and placement, obtain separate go-ahead; verify transparent edges, pod mask, character scale, glass/fluid occlusion, and protected plate pixels. Preserve the original portrait source. Review and approve the composite before locking as a frame.
- [ ] Other seven featureless occupants, remaining matched transitions and scale/timing verification remain pending.


## 2026-12-04 — Wave third-pod composite Revision 01 approved

- [x] Correct third right pod composite explicitly approved; original sources, exact reviewed frame and layered backup verified. Earlier unauthorized generated second-pod result rejected.
- [ ] Next: seven featureless test subjects, with no distinct identities or character designs. Reuse approved anonymous silhouette artwork as localized non-generative elements; verify available source(s), propose masks for L1-L4 and R1/R2/R4, retain Wave and all surroundings exactly, show full canonical prompt and obtain separate authorization and result approval. Do not import old pod-room architecture or lighting.
- [ ] Remaining matched transitions, architectural scale and timing verification pending.


## 2026-12-04 — Full containment chamber occupancy frame approved

- [x] All eight pods occupied; Wave's correct third-right-pod reference and seven featureless subjects approved. Exact prior frame and protected pixels verified; 42-entry layered archive saved.
- [ ] Next outstanding matched transition: concealed ground-floor lift. Recover exact approved closed-panel production plate and separate approved open-state reference; inspect approved foreground right-wall bay and lift interior. Open reference is not a matched animation frame. Propose motion direction, authorized aperture and occlusion; unresolved mechanism details require user approval before compositing. Preserve existing staff-only key-card access and no public-side indicator/button. Full canonical prompt and separate go-ahead for every new artwork edit.
- [ ] Other matched door transitions, architectural scale/elevation, physical clearances and animation timing remain pending.


## Mandatory artwork delivery labels (user confirmed 2026-12-04)

Every artwork delivery, including generations, composites, edits, retries, revisions and rejected results, must display the artwork directly and include an individual full-resolution download link. Immediately beside that link identify its asset type (frame, keyframe, plate or element, or the actual reference-sheet type where applicable), approval status, resolution and file format. A plate is a background source; an element is an isolated compositing asset; a frame is a composed still; a keyframe is a frame designated for a significant animation/shot state. Do not label an unassigned composite a scheduled keyframe merely because it is approved. Include the existing style/anatomy/continuity verification and approval/correction options as applicable; after final approval provide the updated verified backup link. Do not return raw filesystem paths in place of artwork or download links. This delivery rule does not alter any approved artwork, story or technical specifications.


## Ozzy post-charge wrist-grip element approved

- [x] Isolated source approved and exact PNG archived with limitations.
- [ ] When the opening beats 21–22 shot is prepared, identify/reuse its existing matching plate first, verify camera and lighting, then obtain separate authorization for any necessary chroma extraction/composite. No new plate or additional poses unless required by the shot. No keyframe assigned yet.

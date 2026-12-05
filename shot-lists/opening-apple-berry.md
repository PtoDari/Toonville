# The opening, the apple berry: shot list

Beat 23 in [STORY.md](../STORY.md), under Scenes, the end of the opening: Ozzy walks over to an open fruit stand with no vendor, takes an apple berry without paying, and eats it as he goes back into the shadows. The user set on 2026-12-05 that he keeps his balaclava on, and the bite comes only once he's in the shadows, so no frame shows his mouth or how the mask moves. The same day, the user set the stand's place in the D. Bell marketplace, with its plate, below. Any keyframe or clip is made and approved on its own, with its prompt shown first.

Whole scene, from canon:
- Night, just after the rain: no rain falls, the pavement is wet. Prompts use the Night line after the rain.
- Ozzy: main outfit with the jacket, balaclava on, no staff (sheet: `characters/ozzy/ozzy-main-outfit-jacket-balaclava-no-staff.jpg`). Golden staff: absent. His crackle has faded, from beat 22.
- Story moment: quiet. His pain has passed, so his indigo doesn't show in the scene.
- The apple berry: apple-sized and apple-shaped, red `#FC6960`, pale yellow seeds `#F4D48C`, a leafy crown in fresh leaf green `#9CD086` instead of a stem.

## The plate, 2026-12-05: approved

[`EP01_CL09_AppleberryStand_Plate_V02_APPROVED_1920x1080.png`](opening-apple-berry/EP01_CL09_AppleberryStand_Plate_V02_APPROVED_1920x1080.png), 1920×1080, SHA-256 `1f1b7097d181b2ffd8b934c6c2d0f76681d6f1ffdd431e6387cd726756bb59f9` for the copy received. The user sent it twice on 2026-12-05, named approved, the second time in answer to whether beat 23 moves to the D. Bell marketplace. It's locked like any approved plate. Its description and known differences are in README.md, under the D. Bell marketplace's sheets.

- **Camera:** about eye level, looking along the stall, which fills the right of the frame; the vanishing point sits low on the left, at the fountain.
- **Main light:** the stall's warm white lanterns `#FDF0D4`, from the viewer's right and above, become the rim light of anyone at the stall. The market's pink and cyan neon reflects in the wet paving on the left.
- **Where Ozzy stands:** on the open wet paving in front of the stall, on the left half of the frame.
- **Still TBD:** how Ozzy gets back to D. Bell after fleeing it in beat 20, and which alley he walks into afterward.

## The keyframes the user sent, 2026-12-05

The user sent two keyframes on 2026-12-05, made in other work, and said they're the same: both show the approved plate's layout. They were checked pixel for pixel against the locked plate, below. Since they came from the user, the element prompt in [`prompts.txt`](opening-apple-berry/prompts.txt) wasn't sent and isn't needed for them.

- **K01, Ozzy walks up (draft):** [`drafts/EP01_CL09_K01_Approach_V01_DRAFT_1920x1080.png`](opening-apple-berry/drafts/EP01_CL09_K01_Approach_V01_DRAFT_1920x1080.png), 1920×1080 PNG, SHA-256 `1b43c0c2624e9aabbd097e959898b3fb5034fa1db8f023a4a161de338b325cfe`, kept as sent. He walks toward the stall, turned toward the viewer's right, his right side to the camera and his left arm swinging forward. Plate check, `audit_plate.py` against the locked plate with his figure as the mask (the 86,860 pixels that differ from it, all from x 290 to 634 and y 393 to 992): PASS, zero changed pixels outside it. Found:
  - **Governor chip:** a raised dial on a band, like a watch, on the outside of his left wrist. It's flush inside that wrist, which is turned away here, so it doesn't show.
  - **"$" tattoo:** on the back of his left hand. It belongs on the web between his left thumb and index finger, which isn't visible here.
  - **New Era flag:** on the right side of the balaclava, the side facing the camera. It's on the left side, turned away here.
  - **Wet paving:** no contact shadow or reflection under him. Adding them is a shot-only plate revision, made by hand, as for beats 21 and 22.
  - **Passes:** his right hand is bare; the chain, white bunny, royal blue lining, grey bomber, cuffed blue joggers, white socks and blue Cortez match; no staff, no crackle, and no mouth shows.
- **K01, fixed by hand (draft):** [`drafts/EP01_CL09_K01_Approach_V02_DRAFT_1920x1080.png`](opening-apple-berry/drafts/EP01_CL09_K01_Approach_V02_DRAFT_1920x1080.png), SHA-256 `7cb3a40a0c953166d18baf5a8dc9eeb0f727ed6b9221a97b1886377b2f160068`. Made in this project from K01 as sent, with no generator, by [`hand-fixes/fix_k01_v02.py`](opening-apple-berry/hand-fixes/fix_k01_v02.py): the flag filled with the mask's own navy, the "$" filled with the hand's skin, and the jacket's ribbed cuff extended over the chip, ending on an inked line across the forearm with skin below. 684 pixels changed, all inside the mask declared for the edit, [`hand-fixes/mask-k01-v02.png`](opening-apple-berry/hand-fixes/mask-k01-v02.png) (SHA-256 `5367081e19f67844330bbe21795aeff88b0efbc6b474c071213f80869128c10a`), which lies wholly inside his figure. Plate check against the locked plate: PASS, zero changed pixels outside his figure. It still has no contact shadow or reflection. Status: draft, awaiting the user's review.
- **K02, Ozzy reaches into the crate (approved):** [`EP01_CL09_K02_Reach_V02_APPROVED_1920x1080.png`](opening-apple-berry/EP01_CL09_K02_Reach_V02_APPROVED_1920x1080.png), 1920×1080 PNG, SHA-256 `a53b78ab06cbef48017525d159ce744e941349f76d6b2a9defb2a88a46cf89a6`, sent by the user named approved, and recorded as approved, as it is. He leans toward the crate at the stall's left end, his bare right hand reaching into the apple berries, his left hand at his far side. Plate check: it isn't a composite on the locked plate. Its background is redrawn: 2,065,679 of its pixels, 99.6%, differ from the plate, by 12 levels on average and up to 255, with the same layout, fruit and signs, but softer. Under the plate lock, it stands as a frame-only exception, and the plate stays as it is. Exceptions, where the written rules win:
  - **Plate:** redrawn, as above. A clip from K01, on the locked plate, to K02 would need its background matched, or K02 rebuilt on the locked plate.
  - **Governor chip:** a raised dial on a band, like a watch, on the outside of his left wrist.
  - **"$" tattoo:** on the back of his left hand.
  - **New Era flag:** on the right side of the balaclava, the side facing the camera.
  - **Passes:** his right hand is bare; the chain, white bunny, royal blue lining, grey bomber, cuffed blue joggers, white socks and blue Cortez match; no staff, no crackle, and no mouth shows.

# MW-01 — Final medical wing location continuity audit

**Status:** Audit draft — awaiting explicit owner location approval. Seven individual references already approved. This report does not approve new canon, story action, shot plates, or the overall series backdrop.

## Sources checked
Live `PtoDari/Toonville-Prototypes` main: README.md blob `3d80026156f88a5b87aa2441fa7d7b7a70838f7c`; STORY.md `8eafe23ee44546a69ba26fe6d00b8053ed5dd896`; WORKFLOW.md `4633fb468de81a53096d5a48330995fb77026eda`; MW-01 blueprint and camera/movement dated approval records. Inspected five original image files, both approved technical PNGs, both coordinate JSON files and source file checksums. The recorded dimensions are nominal fictional architecture, not surveyed measurements.

## Reference audit
| Reference | Status | Limitations retained |
|---|---|---|
| Establishing wide | Approved original; hash matches | Joined-looking benches, gallery header, exact cell divisions uncertain; older master style used |
| Reverse | Approved original; hash matches | Lamp face variation; only three monitors visible; gallery header |
| Gallery overlook | Approved corrected original; hash matches | Exact height not verifiable; panel/lift appear on rear plane, console design differs; Wave identity not verifiable |
| Holding cell | Approved original; hash matches | Sliding track, lock operation and precise dimensions not verifiable |
| Overhead | Approved original; hash matches | Extra left doorway, equipment carts, lights, bench-top monitors, gallery and cell orientation differences; not measured geometry |
| MW-01 blueprint | Approved vector reference; source hashes match | Furniture footprints, exact spacing, wall/slab thickness, door hardware, railing details and vertical datum relationship provisional |
| MW-01 camera/movement | Approved technical reference; source hashes match | Camera heights, lenses, exact optical match and physical clearances TBD; planning-only routes |

All five generated references retain their documented outline/hatching/reflection differences. Technical plans intentionally omit cinematic effects. No unapproved new geometry or style changes follow from the audit. Written canon and the nominal geometry of the approved vector plan govern. Earlier rejected drafts remain non-canon.

## Architecture and lighting
Wing 20 x 12 m, ceiling 4.5 m; gallery 20 x 3 m, underside 4 m above containment floor (independent datum); centered 3 x 4.5 m opening; four cells approximately 2.5 x 3 m each; corridor door 1.52 x 2.44 m on right end; laboratory bench height 0.91 m. Four operating tables, four ceiling-mounted surgical lamps, four benches and wall monitors, four holding cells. Cells open onto the aisle; narrow sliding doors lock from the medical wing side only. No extra left doorway or table carts. Windowless nighttime interior; no indoor rain.
Steel #4E7498; floor #7190BB; monitors #204590; surgical lamps #FEFAE9. Containment chamber: eight pods, four on each side; Wave third right from entrance. Pod glow #A8CEE0, eight ceiling lights #FFFFDB, violet strips #8D58CF. Quiet: normal reflections. Tension: monitors flash reacting character accent. Climax: accent spreads to glass and lamp reflections, surroundings dim. Specific reactive shot plates remain unapproved.

## Independently checked movement
Using exact coordinate JSON, line-segment lengths and distance to provisional rectangular obstacles and nominal wall segments:
- R01: 17.20 m; minimum footprint clearance 0.53 m; wall clearance 0.76 m; no centerline intersection.
- R02: 15.80 m; minimum footprint clearance 0.53 m; wall clearance 0.76 m; no centerline intersection.
Open corridor door assumed; R02 stops outside cells. Neither check certifies character or camera-rig body clearance. Planning cameras A +X, B -X, C -Y toward containment, D +Y toward C04, E vertical down. No camera has a surveyed lens or height.

## Storage verification
Local SHA-256 values for five original art PNGs and both technical PNGs match their respective approval records. The four source files in each of the two technical packages also match recorded hashes. The five 1920x1080 visual derivatives have exact matching Git blob SHA values on main:
- wide: `5dfddfd03e58127702ee9a96d6f180394eaa0776`
- reverse: `02f95432381c3e18a17f71f8ab7628cb15f4b5d2`
- gallery: `b66e8a5f0537c3cec20bb1808e496b532625f16e`
- holding cell: `4368cecb9c90738ab4438fe4467421d0a4281868`
- overhead: `bc205711f67d5628f00546ed169ba836f225ca9e`
Both technical approval records present on main; both expected editable SVG paths returned 404. Technical source-file repository backup is not complete. Exact local copies remain in their approved ZIP packages.

## Approval gate
Location reference collection passes with documented exceptions. Recommend owner approval of the medical wing location aesthetic and established geometry only. Preserve all seven exact source references and keep differences and TBDs intact. A visual doorway of known nominal size exists in the wide view, but exact perspective/character scale calibration is not established. Further shot-specific plates, camera/lens calibration, physical clearance checks, any required reactive states and full series backdrop approval remain separate. WORKFLOW section 4 requires the complete backdrop aesthetic for all needed locations before storyboarding. No GitHub writes were made for this audit; record the final decision only after explicit owner approval.

## Final owner decision — 2026-11-26 (America/Denver)
The user explicitly replied “Approved” to the final location continuity audit and its stated scope. MW-01 medical wing location aesthetic and established nominal geometry are approved as complete at the location-design level. All seven individually approved references remain unchanged; their documented visual exceptions and provisional/TBD details remain in force. This decision supersedes the pending approval status in the historical audit above. No new architecture, story action, shot plate, reactive-state plate, camera/lens calibration, physical clearance certification or overall series backdrop approval follows. Preserve the original source files and historical captions. The separate technical source-file GitHub backup remains incomplete as of the audit; exact approved packages remain available in production storage.

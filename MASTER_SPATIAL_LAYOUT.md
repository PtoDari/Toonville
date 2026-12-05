# Toonville — Master Spatial Layout

Revision 03 | 2026-12-05 | Canon register (not a surveyed map)

## Authority and use

Derived from the current `PtoDari/toonville-prototypes` main branch: README.md, STORY.md, WORKFLOW.md and the CL09 shot list. README.md and STORY.md remain authoritative. This register indexes existing approved decisions; it does not establish new locations, dimensions, bearings or plot. All relationships marked TBD remain unresolved. Use existing asset IDs and blueprints; no replacement IDs are assigned.

Permanent location lock: preserve every established building, footprint, orientation, dimension, entrance, route, adjacency and sightline. The camera moves; the architecture does not. Use exact approved plates for their own camera positions. Lighting, weather and separately approved story-driven state changes may vary without relocating structures. Any actual change requires explicit user approval and a canon revision. An image exception is not new spatial canon.

## 1. Planet and continent

- Lepus is the planet; Daiya is a continent. Midtown, the Diamond District and Sunnymead are cities on Daiya, not districts of one city.
- Midtown lies west of the Diamond District; Sunnymead lies southeast of the Diamond District, near the Forbidden Foliage.
- Crystal Tower is lodged at the foot of Crystal Mountain in the Diamond District. The frozen side and lush far side are distinct.
- Forbidden Foliage occupies Daiya's southernmost coastal region beyond Crystal Mountain. Its hidden entrance is at Sunnymead's edge, blocked by two enormous trees, roots and large Venus flytraps.
- Amethyst Path leads toward Forbidden Foliage behind Crystal Tower. The Tall Whites' underground tunnel and the tower's true doors caved into the mountain are the two established routes through the mountain. The Lebensborn hidden exit is NOT a third through-route.
- Exact regional borders, coordinates, distances between cities and planetary scale remain TBD.

## 2. Midtown — locked relationships

| Place | Established relationship | Still unresolved |
|---|---|---|
| Chase Tower | Dominant central landmark; circular public plaza at base; elevated transit connects to tower, including internal and attached stations | Exact footprint and coordinates |
| D. Bell Marketplace | Directly across the street from Chase Tower, opposite its public plaza | Exact footprint dimensions and compass orientation |
| Orion | Near central commercial area; within walking distance of D. Bell; ground floor of apartment building with seven residential floors above | Exact city coordinates and public walking distance |
| AL001 (Orion side alley) | Orion on left entering from main Midtown street; loading bay/electrical cabinet along alley; continues beyond bend | Absolute compass bearing and full building footprints |
| AL002 (Midtown alley) | Connects R003 and R001 on approved MT-00 Rev01 blueprint; distinct from AL001 | Surveyed dimensions and camera stations where not approved |
| Industrial generator | Behind an older low-rise Midtown industrial building; Toriyama memorial above generator, left of back door in approved view | Exact connection to service passage and D. Bell market |
| Apple berry stand | Inside D. Bell Marketplace, CL09 approved plate | Exact market coordinates, return route and departure alley |

AL002 travel from R003 toward R001: footbridge, recessed charging wall on traveller's right, then R001. Reverse from R001: wall on camera left nearer R001, then footbridge. Off-screen R001 street transition connects toward AL001. CAM-AL002-FWD looks toward R001; CAM-AL002-REV toward R003. Optional CAM-TRACK remains proposed. MT-00 Rev01 geometry remains unchanged.

## 3. D. Bell Marketplace — permanent internal layout

| Feature | Locked position or structure |
|---|---|
| Main entrance | Public-facing market entrance, visible from Chase Tower plaza |
| Market organization | Square layout with inward-facing rows of open-air stalls, merchandise sections and open pedestrian walkways |
| Central crystal fountain | Central anchor with circular seating edge |
| Section markers | Crystal shards and floor-level diamond markers at section entrances; steady crystal illumination |
| Drip (滴) | Main pedestrian shopping corridor, right when entering main entrance, opposite open-air stalls, within walking distance of central fountain |
| Apple berry stand | Inside marketplace, fixed approved CL09 camera view; stall occupies frame right, fountain toward left vanishing point |
| Rear service entrance | Connected to separate service road; steel mesh gate, clear width 4 m, height 3 m; slides left when facing entrance |
| 商 boutique | Enclosed upscale clothing boutique with concealed fitting-room access to underground trading network; whether identical to Drip is TBD |

**Connectivity diagram (not to scale; not a floor plan):**

```text
Chase Tower public plaza
          |
    Public street
          |
D. Bell main entrance
          |
Main pedestrian shopping corridor
   |                         |
Open-air stalls      Drip (entry-right)
          |
Central fountain / market walkways
          |
Rear service access (connection only)
```

The diagram conveys relationships, not a straight-line axis or exact storefront station. The apple berry stand's relation to Drip is deliberately not plotted. No exact market dimensions or new alley are inferred.

Locked references: `locations/d-bell/d-bell-drip-storefront-night.png` and its `-16x9.png` derivative; `shot-lists/opening-apple-berry/EP01_CL09_AppleberryStand_Plate_V02_APPROVED_1920x1080.png`. CL09 K01 is approved; K02 is an approved frame exception, not a replacement plate.

## 4. Orion–D. Bell chase route

Approved decisions 01–95 (2026-11-27/28) and the existing precision overhead blueprint govern. Nominal loading-bay-to-rear-entrance centreline route: **150 m**.

| Segment / feature | Approved specification |
|---|---|
| AL001 road | 8 m roadway; 1.5 m sidewalks each side |
| Loading bay to bend | 40 m |
| Bend | 30° left, radius 8 m |
| Bend to passage junction | 10 m, includes curve |
| Passage entrance | Right branch, 90° |
| Service passage | Straight, 60 m junction-centreline to junction-centreline; 3 m clear width; 9 m walls; open sky |
| Passage exit | 90° junction; turn left onto service road |
| Rear entrance approach | 40 m; 6 m roadway plus 1.5 m sidewalks each side; market on traveller's right |
| Chain-link fence | Traveller's left, parallel to road; 10 m length, 2.4 m height, 2 m post spacing, 8 cm posts; setback 1.5 m from road edge; nearest end 5 m before rear entrance |
| Rear gate | Dark grey steel mesh, 4 m clear width × 3 m high; closed during chase; slides left facing entrance |
| Van | On market side/right, aligned with rear gate, facing D. Bell; intact gate and fence after impact |

```text
Loading bay --40 m--> left bend --10 m (including curve)--> right branch
          --> straight service passage (60 m) --> left onto service road
          --> 40 m approach --> rear entrance
```

Passage lamps alternate sides at 5, 15, 25, 35, 45, 55 m from junction; first left toward D. Bell, mounting height 3 m. Recessed pipes both walls, 15 cm diameter, mounting height 2 m, maintain clear width. Flat passage/service-road ground. Return uses same passage. Existing route model uses 1 m planning grid; the nominal 150 m is not a surveyed walking distance. First lamp junction mounting, precise offsets, vehicle swept path, exact generator/market connection, and absolute coordinates remain unresolved. Do not reinterpret older route TBDs as overriding later approved decisions.

## 5. Crystal Tower — vertical organization

Fixed top to bottom:

1. Spire
2. Mechanic room
3. Control room
4. Cafeteria
5. Public tower floors and concourse
6. Ground floor main entrance and staff-only back corridor
7. Medical wing
8. Lebensborn containment chamber (lowest stop; no separate orphanage floor)

- Hidden ground-floor lift: plain panel on right side wall in approved forward corridor view toward decorative crystal end wall (left in reverse). Staff key-card access; no public-side button or light. Exact panel bay TBD.
- Medical wing above containment chamber; observation gallery looks down into pods. Separate sleeping ward off left end wall opposite lift corridor door; ward entry between supply cabinets. Ward 12 m wide along end wall and about 8 m deep; door 2.44 m tall × 1.52 m wide.
- Main lift connects staff-only ground-floor stop, medical wing and containment chamber. Containment is lowest stop. Other public floor access and exact lift geometry TBD.
- Containment: eight pods, four per side; Wave third on right from doorway looking toward sealed back wall. Bypass-controller dock on left by last pod. Central floor grates. Main lift in right wall.
- Ozzy's special chamber is separate from other children, about halfway along corridor beyond containment doors, on right. Older corridor art lacks verified chamber placement; it must not erase the written location.
- True ship doors are caved into mountain; precise interior connection and public hangar arrangement TBD. Existing approved dormant, awakened and flight configurations remain distinct story-driven states of same vessel.

## 6. Lebensborn concealed exit

- Interior concealed steel door connects through mountain rock to a secluded Diamond District side alley on frozen side, near Crystal Mountain. No houses embedded in this local cliff; other mountainside estates remain canon.
- Exterior entrance concealed in natural rock face, not adjoining building. Rock panel slides right when viewed from outside; biometric palm recognition beside entrance. Existing interior activation unchanged.
- Connecting passage: 100 m long, 2.5 m clear width, 5 m high, stairless, gently descending toward Lebensborn and gradually curving right entering from outside. No branches or other rooms. Recessed supports every 10 m, smooth natural stone floor and twin concealed drainage slots; gradual rock-to-steel transition.
- Exact numeric gradient, elevation difference, opening dimensions and endpoint support count TBD. This exit does not traverse the mountain to Forbidden Foliage.

## 7. Forbidden Foliage and Ozzy's hideout

- Sunnymead's forest edge leads to hidden entrance, beyond which alien plants begin. The two enormous entrance trees support Ozzy's single suspended cocoon-like hideout, not a home embedded in either trunk.
- Separate concealed hover-bike ramp and forest-controlled visitor entrance; enclosed bike bay, open-plan interior and raised sleeping area. Outdoor meditation platform beside stream, reached by branches. Stream comes from hidden forest spring.
- One large tribal settlement deep in forest, with tree and ground homes, markets, elder residence, Guardian/hunter quarters, healer facilities and spiritual spaces. Council space at mountain peak. Water source near beach waterfalls; sacred waterfalls and mountain base.
- Tall Whites' underground facility on far side before Forbidden Foliage. Exact path lengths, settlement coordinates, hideout dimensions and interior positions not yet established beyond written specifications.

## 7A. Sunnymead — Fades boxing gym

- Fades is an established boxing gym in a dense, weathered Sunnymead block on Daiya. The same gym operates legitimately by day and hosts underground fights at night; it is not two separate venues.
- Lock the approved night exterior: street-facing public entrance, large viewing window, crimson `#770A20` “Fades” and boxing-glove neon above the entrance, exterior stairs and elevated metal walkways, weathered multi-level architecture and separate street-level concealed maintenance-panel entrance. Preserve their relative placement from the approved reference.
- The concealed entrance is a large vented metal utility door with warning markings and a keypad. Members use a shared access code; its exact value and mechanism remain undecided.
- After hours the gym appears closed from the street. Its approved night exterior shows the boxing space illuminated and visible through the window, an image-specific exception; the sign also appears brighter red than the written crimson specification.
- Exact street/block coordinates, compass orientation, distance or route to other landmarks, building dimensions beyond the approved view and gym interior layout remain TBD. Do not move or redesign the existing exterior to resolve those gaps.
- Source: README.md, Sunnymead → The Fades boxing gym. Approved night exterior is referenced there; no binary path or checksum is asserted here.

## 7B. Additional established spatial anchors — audit 2026-12-05

These are indexed existing canon, not new geography or redesigns. The original detailed README entries, approved plates and measured blueprints control exact geometry.

| Place / structure | Established anchor | Source in README.md |
|---|---|---|
| Diamond District avenues and mountainside luxury estates | Crystal Tower at foot of Crystal Mountain; steel-white avenues, ice roads, diamond sidewalks, skybridges; 3.05 m standard entrance doorway. Estates built into/against escarpment, some hovering platforms. Do not place residences in the secluded hidden-exit cliff section. | The Diamond District |
| Orion exterior | Seven residential floors above club; fire escapes on floors 4–7; opposite building thirteen storeys; public entrance recess, sliding glass doors, canopy, loading bay and approved memorial positions preserved. McDuffie memorial on left facing entrance; corrected lettering governs. | Orion, Wave's nightclub |
| Orion interior | Entrance lobby opens directly to central dance floor; lounge booths on both side walls; bar spans whole rear wall; separate bathrooms near back-right when viewed from entrance; DJ platform centered over dance floor, accessed by Wave from roof, no public stair/ladder. Platform underside 4 m, deck 0.4 m, glass walls 2.6 m, top 7 m, ceiling 9 m. | Orion — Layout and Scale |
| Crystal Tower control room | 20 m wide × 30 m deep × 9 m high envelope, not a rectangular footprint. Two 6 m generator assemblies. Sealed gate 1.8288 m wide × 3.048 m high; surrounding arch 4 m × 5 m. Panoramic window envelope 18 m × 8 m centered X=1–19 m, Z=0.5–8.5 m. Command platform envelope 14 m × 6 m at X=3–17 m, Y=24–30 m, Z=1.2 m; centered 4 m stairs with eight 15 cm risers and 30 cm treads. Use existing coordinate datum and complete LC-01 records. Interior is manufactured spacecraft architecture, mountain rock outside window only. Approved oblique floor-plan image has known exceptions; not a survey. | The Crystal Tower's control room |
| Crystal Tower rooms and corridors | Keep mechanic room, control room, cafeteria, public concourse, ground-floor entrance, staff-only back corridor, concealed lift, medical connecting corridor, medical wing, sleeping ward, observation gallery, containment chamber, Ozzy's special chamber and hidden exit independently indexed. Preserve separately approved forward/reverse/open/closed references, not interchangeable camera plates. | Inside the Crystal Tower and dated room-specific approvals |
| Amethyst Path | Behind Crystal Tower, toward Forbidden Foliage; preserve approved ice-road and tower-back view. | Amethyst Path |
| Tall Whites' underground facility | Far side of mountain, before Forbidden Foliage; illegal space trade facility. Appearance and measured layout TBD. | The Tall Whites' underground facility |
| Sky structures | Small anti-gravity-supported structures with anti-magnetic shield against mountain, restricted to wealthiest. Exact locations, altitude, appearance and dimensions TBD. | The sky structures |
| Sunnymead / Fades | Neglected city, vegetation increases toward forest boundary; Fades exterior and separate public/concealed entrances fixed as recorded in section 7A. | Sunnymead; The Fades boxing gym |
| Forbidden Foliage / tribal settlement / Ozzy's hideout | Preserve entrance trees, suspended hideout, forest entrances, stream and platform, deep-forest settlement, mountain-peak council space, beach waterfalls and sacred places. Exact inter-location coordinates TBD. | Ozzy's hideout; The Forbidden Foliage; STORY.md tribe culture |

### Reference discovery

[MASTER_ASSET_INDEX.md](MASTER_ASSET_INDEX.md) lists the complete repository tree at audit time and filename mentions in README.md, STORY.md and WORKFLOW.md, including drafts and exceptions. Consult source records for actual approval. No claim is made that every referenced asset binary has been recovered. Repository paths, source text and actual image bytes are distinct evidence. Preserve exact reviewed files when available.

## 8. Outstanding spatial work — resolve only when a shot requires it

- D. Bell: exact Drip-to-apple-berry relationship, individual shop/stall positions, marketplace dimensions, departure alley, route back from generator.
- Midtown: integrate existing MT-00 Rev01, Orion–D. Bell precision blueprint and approved city hologram with exact placements only after verification. Do not redraw approved geography.
- Crystal Tower: exact floor counts/heights, lift panel bay, true-door and hangar connections, corridor/special-chamber consistency.
- Sunnymead: Fades' exact street placement, connections to other landmarks and interior layout remain TBD.
- Wider Daiya: coordinates, distances, borders, mountain and coastline scale.

## 9. Maintenance protocol

Before each shot, identify its registered place, route and camera, check direction from the same reference viewpoint, reuse the correct locked plate, and verify fixed landmarks and entrances. Record approved additions with date, source, relationship/dimension, reference asset, limitations and remaining TBDs. Never silently move a structure or adopt an image defect. Update this register when a new spatial decision is approved; existing approved source files and exceptions remain unchanged.

Source sections: README.md — Locations, Daiya the continent, Midtown, AL002, Orion, Chase Tower, D. Bell marketplace, Sunnymead, Crystal Tower and its interiors, Lebensborn, Amethyst Path, Ozzy's hideout, Forbidden Foliage, Permanent spatial continuity; STORY.md — world and opening beats; WORKFLOW.md — spatial continuity; shot-lists/opening-apple-berry.md — CL09. This is an indexed register, not an exhaustive replacement for detailed blueprints or the canon files. Source artwork binaries and exact camera geometry were not independently surveyed in this compilation.

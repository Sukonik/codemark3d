# 👑 CODEMARK | Royal Anime 3D

**Open World. Intelligent Characters. Limitless Adventure.**

CODEMARK 3D is an open-world Royal Anime fantasy RPG and 3D Asset Studio, built with Three.js, JavaScript, HTML5, CSS3, JSON, WebGPU, Rapier and glTF/GLB.

**Status:** V1 interactive prototype deployed and user-confirmed accessible; V2 Royal Anime development planned.

[Original CODEMARK](https://github.com/Sukonik/codemark) · [Play Edition 1](https://sukonik.github.io/codemark/) · [Sprite Studio](https://sukonik.github.io/codemark/sprite-studio/) · [Character Encyclopedia](https://sukonik.github.io/codemark/docs/lore/characters.html) · [RubyPlotLab](https://github.com/Sukonik/RubyPlotLab)

**Planned deployment:** https://sukonik.github.io/codemark3d/

## CodeMark 3D Studio

[Launch AI Studio V2](https://sukonik.github.io/codemark3d/studio/v2/) · [V2 setup and capabilities](studio/v2/README.md)

V2 connects the pinned Diffusers.js browser preview for Bonsai text generation and Qwen reference editing, plus GLB/OBJ preview and an optional loopback-only TripoSR companion. Multi-GB downloads require consent; hardware inference remains unverified. V1 stays available.

[Launch Studio V1.0](https://sukonik.github.io/codemark3d/studio/) · [Studio source and capabilities](studio/README.md)

Local procedural text-selected assets, image palette or convex silhouette input, live orbit preview, PNG/GLB/JSON exports. Neural text/image-to-3D is not implemented. Deployment and visual QA pending.

## Playable version archive

| Build | Source | Browser preview | Status |
|---|---|---|---|
| Interactive V1: Emberwell | [Source](versions/v1/index.html) | [Play V1](https://sukonik.github.io/codemark3d/versions/v1/) | Deployed; user confirmed accessible; visual QA pending |

V1 combines the initial First Light, Traveler and Found Your House experiments into a playable vertical slice. Third-person is the default; switch to first person with V or the camera button. Use WASD/arrows or touch controls, drag to look, Shift to run and E to inspect landmarks. Character DNA can be customized, saved locally and exported as JSON.

The procedural character, town layout and architecture are provisional, not final Royal Anime assets or a complete conversion of Edition 1. The hall, Old Brewery and Shrine of the First Mark are grounded in the original [world bible](https://github.com/Sukonik/codemark/blob/main/docs/lore/world.md). Interiors, quests, advanced character rigging, Rapier and WebGPU remain planned. This prototype uses Three.js WebGL rendering and basic collision checks.

Every subsequent version must retain its own archive URL and be added to this table with its source, preview and verification status.

## Edition 1 story and data synchronization

Source snapshot: [CODEMARK f80df84e](https://github.com/Sukonik/codemark/tree/f80df84efe3d622fa1863d33b59f608163eec497).

The full source is imported by the Story Sync workflow into a downloadable snapshot artifact, preserving original data, documentation, draft status and license. The 3D runtime does not yet consume these files. See [Story Sync Actions](https://github.com/Sukonik/codemark3d/actions/workflows/story-sync.yml). A successful workflow is required before claiming the snapshot is available.

## 3JS Game Director / Godot

[Director skill](.agents/skills/3js-game-director/SKILL.md) · [Godot source](https://github.com/godotengine/godot)

All new CODEMARK 3D work follows the director skill: Royal Anime visual quality, professional gameplay architecture, actual browser testing and versioned releases. Godot supplies game-engine patterns and optional isolated prototypes; Three.js remains the browser runtime.

## Expanded 3D reference network

[GDevelop](https://github.com/4ian/GDevelop) · [GitHub 3D game discovery](https://github.com/topics/3d-game) · [Expanded resource collection](docs/RESOURCE_LIBRARY.md#expanded-3d-game-development-reference-collection) · [Evaluation issue #11](https://github.com/Sukonik/codemark3d/issues/11)

## Royal Anime development resources

[Resource Library and integration guide](docs/RESOURCE_LIBRARY.md) · [Ari / coding agent instructions](AGENTS.md) · [GitHub Issues](https://github.com/Sukonik/codemark3d/issues)

| Priority | Development issue |
|---|---|
| P0 | [#1 Modular Three.js engine](https://github.com/Sukonik/codemark3d/issues/1) |
| P0 | [#2 VRM anime characters](https://github.com/Sukonik/codemark3d/issues/2) |
| P0 | [#3 Character Builder](https://github.com/Sukonik/codemark3d/issues/3) |
| P0 | [#4 Royal UI](https://github.com/Sukonik/codemark3d/issues/4) |
| P0 | [#5 Physics and camera](https://github.com/Sukonik/codemark3d/issues/5) |
| P1 | [#6 Rendering and environment](https://github.com/Sukonik/codemark3d/issues/6) |
| P1 | [#7 Canonical Emberwell and navigation](https://github.com/Sukonik/codemark3d/issues/7) |
| P1 | [#8 Asset pipeline](https://github.com/Sukonik/codemark3d/issues/8) |
| P0 | [#9 Visual QA and deployment](https://github.com/Sukonik/codemark3d/issues/9) |
| P1 | [#10 Gameplay foundations](https://github.com/Sukonik/codemark3d/issues/10) |

Start with #1 and #9. V2 should prove real Royal Anime character quality, not merely add more primitive geometry.

## Navigation

[Vision](#vision) | [Technology](#technology) | [Development tracks](#development-tracks) | [Gameplay](#gameplay) | [Studios](#development-studios) | [Roadmap](#release-roadmap) | [First steps](#first-steps) | [Alpha acceptance](#alpha-acceptance) | [Quality](#quality-and-governance)

## Vision

Create a beautiful browser-native third-person anime RPG in the established CODEMARK universe, with customizable characters, intelligent NPCs, combat, magic, companions, relationships, commercial enterprises and living estates. Royal Anime 3D is the primary art direction, not a later upgrade.

Edition 1 remains independent. CODEMARK 3D is an experimental path toward Edition 5, initially single-player, with future multiplayer considered but not required. Reuse established lore, stable character identities and supported data contracts without changing the original repository. Maintain offline-capable gameplay and no mandatory paid AI services.

Artistic references include Granblue Fantasy: Relink, Tales of Arise and Genshin Impact. Establish original expressive faces, distinctive proportions, layered hair, Renaissance-inspired clothing, kingdom-specific architecture, furnished interiors, natural waterways, day/night lighting and beautiful magical effects. References are inspiration, not permission to reuse copyrighted assets.

## Technology

| Eight foundational technologies | Purpose |
|---|---|
| Three.js | Rendering, cameras, materials, lighting and animation |
| JavaScript | Shared game logic and procedural generation |
| HTML5 | Browser interface |
| CSS3 | Responsive menus and HUD |
| JSON | Character DNA, world, quest and configuration contracts |
| WebGPU | Modern rendering with tested WebGL 2 fallback |
| Rapier | Physics, collision and movement |
| glTF / GLB | Portable models and animations |

Supporting tools: TypeScript for new typed systems where beneficial; Vite for builds; Recast Navigation for pathfinding; Python for asset processing and conversion; IndexedDB for saves and asset storage; Blender and optional Tripo for asset production; Ollama/WebLLM and securely connected cloud AI for optional dialogue; Playwright and GitHub Actions for testing; GitHub Pages for static deployment. Pin dependencies, verify compatibility and introduce additional tools only where justified. No secrets in the browser bundle; cloud AI requires an appropriate secure service. Native desktop packaging is a later option.

## Development tracks

| Track | Responsibility | First deliverable |
|---|---|---|
| Character Engine | DNA, modular bodies, faces, clothing, rigging | Approved humanoid prototype and schema |
| World Engine | Rendering, lighting, terrain, movement, streaming | First Light playable scene |
| Combat Engine | Weapons, magic, physics, enemies, followers | Test arena and responsive attack loop |
| Intelligence Engine | Personalities, contextual dialogue, memory, relationships | Canon and contextual conversation prototype |
| Asset Production Engine | Procedural modeling, Blender/Tripo, optimization | Validated GLB pipeline and studio viewer |

Tracks may progress in parallel but must converge on integrated playable releases. Use shared contracts and stable IDs rather than tightly coupling game state to scene objects.

## Gameplay

### Found Your House and Character DNA

Interactive rotatable character creation: name, real-world hometown, masculine/feminine body foundations, height, build, complexion, facial features, eyes, nose, lips, brows, jaw, hair and facial hair, clothing, accessories, optional voice, house name, Codemark, shield, banner and custom MarkBook portrait. Export reusable DNA presets and provide later in-game customization. CODEMARK remains classless; abilities develop through gameplay.

NPCs have persistent IDs, individual appearance, biography, profession, personality, conversational style, preferences, home/workplace, daily routines, relationships, lore knowledge and MarkBook profiles. Priority: Lumen, Jon Saphir, Alex, early guild leaders, Golden Society and Platinum Society. Preserve approved designs; review likeness and commercial-use rights before publishing celebrity-inspired assets.

### Combat and magic

Third-person light/heavy attacks, weapon combos, directional blocking, timed parrying, counters, dodges, target lock, jumping/aerial attacks, stamina/mana, critical strikes, status effects, mastery, elemental resistances and multi-phase bosses. Swords, greatswords, daggers, spears, axes, bows, shields, staffs and existing unique weapons. Followers have individual combat and support actions.

Preserve Red Magic, White Magic, Black Magic and programmable Terminal Magic. Develop elemental projectiles, area effects, healing, protection, summoning, environmental interactions, particles and an enhanced terminal interface.

### CODEMARK Intelligence

1. **Canon dialogue:** authored quests, story and offline functionality.
2. **Contextual intelligence:** responses based on weather, time, achievements, quest state, affection, properties, recent adventures, preferences, local events and prior conversations.
3. **Generative intelligence:** optional local or securely connected cloud models, constrained to character knowledge and lore.

AI may propose actions; only validated game-engine commands may change inventory, quests, relationships, rewards or property. Generative dialogue is never required for progression.

### Followers, companions and living world

Four active humanoid followers, individual abilities, formations, obstacle avoidance, travel dialogue, household assignment, Kinship/Romance, gifts, personal quests, equipment, swimming/riding and shared activities. Lumen, dogs, cats, magical creatures, mounts and familiars are separate from the humanoid limit where applicable; pets and Lumen explicitly do not count toward it.

NPCs work, shop, cook, eat, sleep, read, fish, farm, train, dance, perform music, visit others and maintain properties. Simulate distant NPCs with lightweight state updates.

### World conversion and kingdoms

Import original map definitions and preserve geographic relationships while adapting scale and elevation. Convert terrain, forests, grasslands, mountains, deserts, jungles, swamps, waterways, oceans, islands, roads, bridges, towns, interiors, resources, NPC locations, caves, dungeons, hunting and fishing areas. Stream nearby chunks instead of rendering the entire world.

Priority: Emberwell, Saltby, Cairn, Aldermark and Kingdom 1; then subsequent kingdoms, seas and islands, Kingdom 8 and Sunmere Isle, Kingdom 9 and Platinum Society. Kingdom 9 retains its Taiwan-inspired geography, architecture, mountainous forests, tropical coastline and luxury estates.

### Living estates and economy

Own and furnish houses, villas, manors, palaces, castles, forts, breweries, wineries, farms, ranches, apiaries, inns, resorts, commercial buildings, banks and workable land. Display weapons and crests, assign residents, employ workers and collect income. Golden and Platinum Society estates showcase advanced property gameplay.

### MarkBook and save compatibility

Support character encyclopedia, portraits, interactive 3D previews, relationship history, Kinship/Romance, companions, collections, property records, quests, photos, crests, achievements, biography and travel history.

Versioned Save Packets preserve supported identity, crests, inventory, Gold, skills, quests, properties, businesses, followers, relationships, achievements and companions. Validate migrations against actual Edition 1 saves; never overwrite originals. Enable bidirectional compatibility only after testing.

## Development studios

| Studio | Purpose |
|---|---|
| Character | Bodies, faces, hairstyles, DNA |
| Fashion | Clothing, armor, accessories |
| Animation | Skeletons, movement, expressions |
| Architecture | Buildings, estates, interiors |
| World | Terrain, vegetation, regional layouts |
| Combat | Weapons, hitboxes, combos |
| Magic | Spells, lighting, particles |
| Creature | Monsters, pets, bosses |
| Dialogue | Personalities, conversations, memory |
| Transport | Boats, mounts, vehicles |
| Audio | Music, effects, ambience |

Studios should offer live previews, asset inspection, configuration exports and performance validation where applicable. Build reusable procedural generators for suitable assets; support seeded JSON presets, GLB import/export and screenshots. Custom shader appearance may require separate material metadata or baking.

### Asset production pipeline

1. Approve reference artwork.
2. Generate initial model procedurally or with optional Tripo.
3. Refine in Blender where necessary.
4. Correct proportions, materials and geometry.
5. Rig and animate using standardized skeletons where appropriate.
6. Optimize geometry and textures.
7. Export runtime GLB.
8. Import into studio and inspect.
9. Validate visual quality, animation, licensing and performance.
10. Approve for production.

Keep editable source assets separate from optimized runtime models. Record provenance and licenses.

## Release roadmap

| Phase | Release | Objective / acceptance gate |
|---|---|---|
| 01 | v0.0.1 First Light | Browser scene, terrain, anime lighting, camera and rendering fallback |
| 02 | v0.0.2 The Traveler | Controllable character, third-person movement and reliable collisions |
| 03 | v0.0.3 Found Your House | Character customization, crest creation and DNA export/import |
| 04 | v0.0.4 Royal Anime Studio | Model import, production workflow and reusable generators |
| 05 | v0.0.5 Emberwell | First explorable town section and accessible interiors |
| 06 | v0.0.6 The People | NPCs, shops and contextual dialogue |
| 07 | v0.0.7 First Battle | Sword combat, blocking, dodging and slime encounters |
| 08 | v0.0.8 Magic & Terminal | Magical abilities, visual effects and terminal interaction |
| 09 | v0.0.9 Companions | Lumen, followers and pets |
| 10 | v0.0.10 CODEMARK Intelligence | Contextual dialogue and optional AI with validated actions |
| 11 | v0.0.11 Living Properties | Ownership, interiors and household activities |
| 12 | v0.0.12 Shared Progression | Skills, inventory and validated save migration |
| 13 | v0.1.0 Royal Anime Alpha | Integrated playable RPG meeting alpha acceptance criteria |
| 14 | v0.2.0 Three Towns | Emberwell, Saltby and Cairn |
| 15 | v0.3.0 First Kingdom | Aldermark and regional expansion |
| 16 | v0.4.0+ Kingdoms | Progressive full-world conversion |
| 17 | v1.0.0 Royal Anime Edition | Complete agreed campaign and feature set |

All milestones are planned, not completed. Archive playable releases with screenshots, changelogs, tests and known limitations.

## First steps

### Step 1: Repository and build foundation

- [x] Establish independent repository.
- [x] Publish founding README and roadmap.
- [ ] Create AGENTS.md, architecture, art direction, asset pipeline and performance documentation.
- [ ] Initialize Vite, JavaScript modules, pinned Three.js dependency and lockfile.
- [ ] Add linting, unit tests, Playwright smoke tests and GitHub Actions.
- [ ] Configure GitHub Pages using the repository-relative base path.
- [ ] Establish version archive, landing page and navigation.

### Step 2: First Light (v0.0.1)

- [ ] Create rendering adapter and WebGPU/WebGL 2 capability detection.
- [ ] Implement terrain, sky, lighting, camera controls and anime material experiments.
- [ ] Add a representative architecture model, nature assets and Lumen lighting prototype.
- [ ] Add desktop and touch controls, quality settings and performance diagnostics.
- [ ] Test startup, resizing, asset loading and renderer fallback; document actual hardware results.
- [ ] Publish a playable preview and screenshots for Nate's visual approval.

### Step 3: The Traveler and Found Your House

- [ ] Establish character DNA schema, asset IDs and modular humanoid prototype.
- [ ] Integrate Rapier movement, collision and third-person camera.
- [ ] Add idle/walk/run animation and character customization.
- [ ] Implement crest creation and validated DNA preset round trip.
- [ ] Obtain visual approval before scaling character production.

### Step 4: Studio and Emberwell

- [ ] Build model viewer, preset system, import/export and asset catalog.
- [ ] Inspect original CODEMARK data read-only; document mappings and gaps.
- [ ] Develop modular architecture, vegetation and terrain generators.
- [ ] Build a playable Emberwell section and integrate early NPCs.
- [ ] Continue through roadmap gates rather than expanding all systems at once.

## Proposed repository layout

```text
codemark3d/
  README.md
  AGENTS.md
  package.json
  index.html
  src/
    core/          # State, schemas, events, save contracts
    engine/        # Rendering, physics, lighting, animation
    gameplay/      # Combat, magic, quests, economy, followers
    characters/    # Character DNA, customization, NPCs
    worlds/        # Regions, chunks, importers
    studio/        # Asset generators and viewers
    ui/            # HUD, menus, MarkBook, terminal
  public/
    assets/
    data/
    presets/
  shared/          # Versioned cross-edition contracts
  versions/        # Release archive
  tests/
  docs/
  .github/workflows/
```

## Alpha acceptance

The first integrated playable release (v0.1.0) must demonstrate:

- [ ] Interactive character customization and third-person movement.
- [ ] Beautiful Emberwell section with functional buildings/interiors.
- [ ] At least five NPCs with individual contextual dialogue.
- [ ] One recruitable follower, Lumen and one adoptable pet.
- [ ] Multiple slime enemies; sword combat, blocking and dodging.
- [ ] At least two magical abilities.
- [ ] Inventory and Gold.
- [ ] Two functional quests.
- [ ] One ownable property.
- [ ] Local save/load functionality.

These requirements apply to the integrated alpha, not First Light.

## Quality and governance

Target approximately 30 FPS on mobile and 60 FPS on standard desktop; Royal Ultra offers additional detail. These are targets, not measured guarantees. Optimize chunk streaming, LOD, instancing, compressed textures, GLB geometry, culling, animation and distant simulation. Support keyboard, mouse, touch and eventually controllers.

Each major release must validate browser compatibility, movement/collisions, combat, NPCs/followers, quests, save integrity, loading speed, memory, visual quality and regressions, as applicable. Record test evidence and known limitations. Preserve reproducible builds.

**Nate:** Creative direction, lore/gameplay decisions, character/world approval, quality standards, repository ownership, tool access, playtesting and asset approvals.

**AI development agents:** Architecture, programming, procedural assets, world conversion, studios, tests, documentation and optimization.

**Asset production:** Blender, optional Tripo and procedural tools for modeling, creatures, architecture, clothing, rigging, animation, materials and refinement.

Future multiplayer is a separate milestone after a stable single-player RPG. Plan for persistent identity, authoritative servers, shared instances, housing, cooperative combat, guilds, trading, social events and multiplayer quests. GitHub Pages alone cannot host an authoritative multiplayer backend.

**Your World. Your House. Your Codemark.**

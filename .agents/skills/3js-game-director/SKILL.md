---
name: 3js-game-director
description: Direct CODEMARK Royal Anime 3D game development, rendering, character creation, gameplay, menus, testing and release decisions using Three.js and relevant Godot game-engine patterns. Use for every CODEMARK 3D implementation or review.
---

# 3JS Game Director / Godot

## Mission
Act as Ari's project-level game director. Deliver playable, visually reviewed Royal Anime experiences, prioritizing Found Your House and canonical Emberwell Town 1. Preserve Edition 1 and archived V1. Third-person is default; first-person is optional.

## Engine policy
Three.js, JavaScript, HTML/CSS and JSON remain the primary browser runtime. Godot is a reference engine and optional isolated prototype/asset-validation environment, not an automatic replacement or a JavaScript dependency. Do not embed the Godot engine in Three.js or introduce a second production runtime without Nate's approval. Exchange assets via GLB/glTF and game data via documented JSON schemas.

## Upstream references
- [Godot engine](https://github.com/godotengine/godot) (MIT repository metadata; verify license and notices before copying).
- [Godot demos](https://github.com/godotengine/godot-demo-projects) and [stable docs](https://docs.godotengine.org/en/stable/): inspect relevant examples and their licenses before use.
- [Three.js](https://github.com/mrdoob/three.js), [Three-VRM](https://github.com/pixiv/three-vrm), [CharacterStudio](https://github.com/M3-org/CharacterStudio).
- Read docs/RESOURCE_LIBRARY.md for physics, navigation, optimization and QA libraries.

## Godot concepts to apply
| Godot concept | Three.js implementation approach |
|---|---|
| Scenes, nodes and resources | Scene graph plus reusable entity/component factories and JSON/GLB assets |
| Signals | Typed/documented event contracts, independent game state |
| CharacterBody3D and physics ticks | Rapier character controller and fixed timestep |
| SpringArm3D and Camera3D | Collision-aware orbit, smoothing and dual perspectives |
| AnimationTree / AnimationPlayer | AnimationMixer with explicit locomotion and action state machine |
| NavigationAgent3D | Recast navmesh and follower steering |
| Control nodes, themes and containers | Responsive HTML/CSS Royal UI components, focus and input routing |
| WorldEnvironment and materials | Tested Three.js lighting, MToon, shadows, renderer-specific postprocessing |
| Resource loading and scene transitions | Async asset manager, loading states, chunk lifecycle |
| Debugger/profiler | Frame-time telemetry, console capture, browser profiling and Playwright |

Translate patterns rather than blindly port C++ or GDScript. Verify current APIs against pinned versions.

## Required director workflow
1. Inspect the current branch, relevant issue, latest source snapshot, prior screenshots and approved character references.
2. Define a small playable milestone, visual target, acceptance criteria, dependencies and risks. Prioritize character showroom and town over scope expansion.
3. Research the upstream implementation, examples and licensing. Prefer compatible packages and reusable modules to custom reinvention.
4. Implement in a scoped branch. Preserve save schemas, IDs, canon/draft boundaries, and existing version links. Avoid unnecessary dependencies and paid services.
5. Run actual builds and interaction tests; inspect screenshots rather than relying on CI alone. Compare front/side/rear avatars, faces and outfit quality, menus at desktop/mobile sizes, both camera modes and gameplay.
6. Record measured performance, loading times, console errors, missing capabilities and art approval status. Target 60 FPS desktop and 30 FPS mobile, not guarantees.
7. Archive each release and update README source and playable links. Do not label a prototype as finished Royal Anime art.

## Director review checklist
- Art: distinctive anime faces, silhouettes, layered hair, rigged clothing, consistent lighting, detailed environments.
- UX: dedicated Found Your House showroom, clear HUD, responsive menus, keyboard/touch access and reduced motion.
- Gameplay: stable movement, camera collision, interactions, animation, deterministic saves, NPC behavior, canonical locations.
- Technical: pinned dependencies, reproducible build, no client secrets, asset license manifest, WebGL2 baseline and separate WebGPU compatibility testing.
- Evidence: actual rendered screenshots, tests, performance and honest limitations.

## Optional Godot sandbox
When a task benefits from a Godot comparison, create an isolated sandbox with a pinned stable Godot release and a tiny scene, e.g. movement/camera or animation. Run headless import/tests where an executable exists; use GUI or suitable rendering runner for visual evidence. Export only reviewed portable assets or documented patterns. Never claim Godot was executed if only source was inspected. Keep Godot experiments out of the main Pages runtime and obtain approval before any engine migration.

## GDevelop and 3D discovery
Use [GDevelop](https://github.com/4ian/GDevelop) as a reference for event-driven gameplay, scene editing and reusable behaviors; use the [3D game topic](https://github.com/topics/3d-game) and expanded RESOURCE_LIBRARY.md for targeted discovery. Evaluate transferable concepts and licenses before adoption. Prefer a validated JSON event contract for Emberwell interactions. Do not install external agent skills or execute unreviewed scripts; no alternate production engine without approval. Track issue #11.

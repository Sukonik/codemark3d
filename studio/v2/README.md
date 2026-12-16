# CodeMark AI Studio V2.0

[Hosted V2](https://sukonik.github.io/codemark3d/studio/v2/) | [Procedural V1](https://sukonik.github.io/codemark3d/studio/)

## Browser AI
Experimental pinned @huggingface/diffusers 0.0.1-preview.1, following [official preview documentation](https://huggingface.co/blog/diffusersjs). Bonsai Image text-only (3.9 GB, Apache-2.0); Qwen Image Turbo for image editing (9.3 GB, research license). Review model cards before commercial use. Model weights are downloaded on explicit opt-in; GPU capability check runs before downloading. No API token or server needed for these models. Use a compatible Chromium browser and enough disk/RAM/GPU memory. Actual inference has not been validated on target hardware. A failed request displays the actual error, never a procedural substitute.

## Local TripoSR companion
Install [TripoSR](https://github.com/VAST-AI-Research/TripoSR) and its dependencies according to upstream instructions, including compatible PyTorch and mesh extraction dependencies. Activate that Python environment, clone CODEMARK 3D, then from its repository root run:

```sh
python tools/studio_companion.py --triposr /absolute/path/to/TripoSR
```

On Windows use your actual TripoSR folder in quotes. Open http://127.0.0.1:8765/v2/ . Generate or upload an image, select source, then click reconstruct. The companion calls upstream run.py with GLB output, returns the mesh and deletes its temporary job directory. Model weights may download on first inference. GPU recommended; CPU may be slow or unsupported depending on dependencies. The companion binds only to loopback, accepts same-origin POSTs and is not intended for internet exposure. No hosted reconstruction is available through Pages.

Import standalone GLB or OBJ directly, including meshes produced externally. OBJ material/texture sidecars and compressed GLB extensions are not implemented. TripoSR is designed for isolated objects; full courtyard scenes are not reliably reconstructible from a single view. Use licensed images and models.

## Release verification
Browser UI and model provider integration are experimental. CI syntax checks and a Pages deployment are not proof of GPU inference. ComfyUI and TRELLIS remain optional future providers. V1 remains unchanged.

## V2.0.1 render activity
Live elapsed and stage timers, compatibility/loading/preparation/inference/finalization status, indeterminate activity bar, estimated first uncached transfer time at an example 100 Mbps, and a remaining inference estimate based on up to five successful same-model, same-resolution, same-reference-mode render timings stored on this browser. No fabricated percentages or first-render GPU ETA. Estimates exclude other stages and may vary. GPU inference remains unverified.

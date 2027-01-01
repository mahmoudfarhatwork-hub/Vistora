# Project Scope

## Product vision

Vistora is an integrated Windows desktop creative suite. Its defining constraint is local-only processing: the application must remain useful with the network disconnected and must not depend on a cloud account, cloud compute, cloud storage, or remote AI API.

## Included product areas

1. Raster image editing: layers, selections, masks, transforms, retouching, color adjustments, and export.
2. Graphic design: vector shapes, text, typography, grids, templates, page/layout tools, and reusable assets.
3. Video editing: timeline, tracks, trimming, transitions, titles, audio mixing, preview, render queue, and export.
4. Audio tools: recording, waveform editing, multitrack arrangement, effects, mixing, and export.
5. Local AI tools: image generation/editing, segmentation, upscaling, transcription, audio assistance, and other capabilities only when a local model/runtime and license allow them.
6. Shared workspace: project browser, media library, history, autosave, recovery, preferences, and resource monitoring.

## Non-negotiable constraints

- No remote AI inference, cloud rendering, upload-based processing, or required online activation.
- No silent telemetry. Any optional diagnostic export must be explicit, local-first, and reviewable.
- Every project must have a documented, versioned file format and a recovery strategy.
- Model downloads are user-initiated and are not required for non-AI editing.
- Features must degrade gracefully when the hardware cannot run a particular model or effect.

## Freemium boundary

A local Freemium model is acceptable only if free and paid functionality can be licensed and activated without recurring cloud checks or mandatory subscription verification. If this cannot be achieved without breaking local-only operation, the product must use a different licensing model.

## Out of scope for the initial product

- Browser-based editing.
- Cloud collaboration or remote rendering.
- Mandatory accounts.
- Cloud AI fallback.
- Requiring every module to ship in the first milestone.

A capability is not implemented because it appears in a roadmap or UI mock. It is implemented only after source code, tests, packaging, and a reproducible user workflow exist.

# Source layout

No application implementation exists yet. Proposed module boundaries:

- app-shell/: desktop startup, navigation, and shared workspace.
- core/: project format, commands, history, autosave, recovery, and preferences.
- media/: import, metadata, previews, thumbnails, and caching.
- image/: raster/photo document model and editing operations.
- design/: vector documents, typography, and layout.
- video/: timeline, playback, proxies, and rendering.
- audio/: recording, clips, mixing, and export.
- local-ai/: model catalog, runtime adapters, and local inference jobs.

Create folders when their first tested implementation is ready. This file documents intended boundaries only.

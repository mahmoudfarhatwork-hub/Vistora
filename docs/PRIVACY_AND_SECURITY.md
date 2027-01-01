# Privacy and Security Requirements

- Project files, imported media, caches, previews, prompts, and generated assets remain on the local device.
- No analytics, telemetry, crash upload, or background network request by default.
- Updates and model downloads must be separate, user-initiated flows with provenance and checksum verification.
- Imported media must be parsed with resource limits and safe temporary-file handling.
- Autosave must use atomic replacement and preserve a prior valid recovery point.
- Plugin execution must be separated from the main process where practical and require explicit trust.
- License manifests must accompany third-party codecs, fonts, plugins, and models.
- Logs must avoid storing media contents, prompts, or personal data unless the user explicitly exports a diagnostic bundle.
- Threat modeling and dependency review are release gates, not post-release cleanup.

# Local AI Strategy

## Principle

AI is a local capability, not a cloud feature. The application must never silently send prompts, images, video, audio, metadata, or project files to a remote inference service.

## Model lifecycle

1. Show model name, version, size, checksum, source, license, and supported tasks before installation.
2. Download only after an explicit user action; verify integrity before making a model available.
3. Store models in a user-controlled local directory and provide a clear remove operation.
4. Inspect runtime compatibility and estimate RAM/VRAM/disk needs before execution.
5. Keep inference inputs and outputs local and expose the active model/runtime to the user.
6. Allow non-AI workflows to work without any model installed.

## Runtime adapter

A common adapter should report supported tasks, precision, device selection, memory requirements, cancellation, progress, and errors. A backend must not be advertised as supported until it is tested on Windows packaging targets.

## Licensing

Model weights, code, tokenizer files, training data declarations, and any bundled runtime can carry different terms. A model is not approved solely because its download is free. Commercial-use, redistribution, derivative, and attribution terms must be checked separately.

## Performance

Use task-specific profiles and explicit hardware checks. Do not promise local video generation or large-model inference on low-memory systems. Offer CPU fallback only when its speed and memory use are acceptable.

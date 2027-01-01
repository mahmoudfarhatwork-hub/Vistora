# Architecture Direction

This document records architectural boundaries, not a final framework selection.

## Application shell

A Windows desktop shell hosts a shared workspace, command system, project manager, preferences, media browser, and module navigation. Image, design, video, audio, and AI modules should share consistent project, selection, undo/redo, asset, and export contracts.

## Core services

- Project and document service: versioned file format, atomic save, autosave, recovery, and migration.
- Media service: import, metadata inspection, thumbnails, proxy generation, cache management, and relinking.
- Render service: bounded task queue, cancellation, progress, deterministic settings, and failure recovery.
- History service: undo/redo transactions and non-destructive operation graphs.
- Resource service: CPU, RAM, GPU, VRAM, disk-space, and model capability checks.
- Local model service: installed model catalog, checksums, provenance, license metadata, runtime adapters, and resource estimates.
- Plugin boundary: explicit permissions, signed or trusted packages, compatibility metadata, and crash isolation.

## Module boundaries

Modules should depend on stable shared interfaces rather than importing one another's internal UI or state. A project can contain image documents, design documents, video timelines, audio sessions, and linked media while preserving independent module schemas.

## Local-only network policy

Production modules must not make network requests for normal editing, rendering, AI inference, account validation, analytics, or project persistence. Network access may be used by a separately invoked user-controlled installer to obtain an update or model package, with clear disclosure and integrity verification. The installed application must continue working offline.

## Technology selection gates

Before adopting a UI framework, media engine, codec stack, graphics API, or AI runtime, record license and redistribution terms, Windows support and deployment footprint, performance on a documented minimum PC, media format coverage, crash recovery, testability, maintenance health, and dependency security.

No technology stack is frozen by this bootstrap commit.

# Vistora — Full Project Study

**Research cut-off:** 1 January 2027  
**Study type:** Product, market, technical, operational, and commercial feasibility  
**Current repository state:** Specification/bootstrap only. No editor, renderer, installer, or AI runtime is implemented.

## 1. Executive decision

**Recommendation: conditional GO — but only as a staged Windows creative workspace, not as an attempt to recreate five mature creative applications in one release.**

Vistora has a coherent differentiator: a privacy-first, offline-capable Windows workspace that brings several creative workflows together. However, the market already has strong free specialist applications. A new product will not win merely by combining their names in one menu. It must deliver a genuinely smoother workflow, a lower learning curve, good performance on ordinary Windows PCs, dependable project recovery, and trustworthy licensing.

The largest risk is scope. Image editing, vector/layout design, video editing, audio production, and local AI are each substantial engineering products. Building all of them to professional quality at once is not a realistic first release for a small/solo team.

**Recommended first commercial-quality release (V1):**
- Windows desktop shell and project manager.
- One complete raster image-editing workflow.
- Basic layout/design composition inside the same project system.
- Import/export, layers, text, transforms, undo/redo, autosave, recovery, and media management.
- No video editor, audio workstation, or bundled generative-AI models in V1.

Video, audio, and local AI remain in the product vision and roadmap, but each must pass its own technical and licensing gate before implementation.

## 2. Product definition

### 2.1 Problem to solve

Creative users often move between separate applications, project formats, asset folders, and export procedures. Vistora proposes a single Windows workspace with consistent project handling and local processing.

This is a hypothesis, not yet validated customer demand. Users may prefer best-in-class specialist tools over an all-in-one environment. Interviews and workflow tests must establish whether the integration is valuable enough to justify switching.

### 2.2 Target users

| Segment | Main job | Likely value proposition | Priority |
|---|---|---|---|
| Beginner creators and students | Make posters, thumbnails, social graphics, and simple edits | One understandable workspace; low setup friction | Primary |
| Independent creators | Produce mixed image/design assets while keeping files local | Unified project and asset workflow; offline access | Primary |
| Privacy-conscious users | Edit sensitive or personal media without cloud upload | Local-only processing and transparent network behavior | Secondary |
| Professional video/audio teams | Produce complex commercial work | Mature specialist feature depth and interoperability | Not the first target |

Do not market V1 to professional video editors or audio engineers before those modules exist and pass real-world workflow testing.

### 2.3 Positioning

**Proposed positioning:** “A private Windows creative workspace for everyday image and design work — your projects stay on your PC.”

Avoid claims such as “replacement for Photoshop, Illustrator, Premiere, and a DAW” until comparable workflows have been implemented and independently tested.

## 3. Market and competitor review

This is a product-level competitive scan, not a quantified total-addressable-market report. No reliable market-size estimate is asserted here.

| Product | Established strength | Implication for Vistora |
|---|---|---|
| GIMP | Mature raster image manipulation; GPLv3-or-later | Basic image editing alone is not a differentiator. GIMP permits commercial use, but distributing modified GPL software carries source-code obligations. |
| Krita | Digital painting, layers, brushes, animation; GPLv3 | A strong free option for painting and illustration. Its official licensing page also states that its application can operate without an internet connection when installed directly. |
| Kdenlive | Multitrack video editor with effects and titles; GPL | Video editing is already served by a mature open-source project. Its Windows build and performance characteristics must be benchmarked rather than assumed. |
| Audacity | Audio recording/editing; GPLv2 | Audio is a separate specialist domain with its own workflow and dependency requirements. |
| OBS Studio | Recording, capture, audio mixing, and streaming; GPLv2-or-later | Vistora should not duplicate a full recording/streaming workflow in its first release. |

**Competitive conclusion:** Vistora should compete on integrated workflow, approachable UX, local-first guarantees, project portability, and recovery — not feature-count parity with mature specialist tools.

### 3.1 Differentiation that can be tested

1. A shared project browser and asset library across supported creative tasks.
2. One consistent save, autosave, undo/history, export, and recovery experience.
3. No mandatory account, cloud project storage, telemetry, or remote AI inference.
4. Transparent hardware checks and graceful degradation when a feature is too demanding.
5. A simpler beginner workflow than a collection of specialist applications.

These are proposed differentiators. User tests must establish whether they are noticeable and valuable.

## 4. Product scope

### 4.1 V1 — mandatory

**Foundation**
- Windows installer and uninstaller.
- First-run hardware/resource check.
- Project browser, create/open/rename/duplicate/archive.
- Versioned project format and migrations.
- Atomic save, autosave, crash recovery, backup copy, and clear recovery prompts.
- Import pipeline with validation and safe temporary-file handling.
- Media browser, thumbnails, relinking, and bounded cache.
- Preferences, keyboard shortcuts, accessible scaling, logs, and diagnostics stored locally.

**Raster editor**
- Canvas, zoom, pan, crop, resize, rotate, flip.
- Layers with visibility, opacity, ordering, and blend modes selected for V1.
- Selection, move, transform, brush, eraser, fill, and text.
- Basic color/brightness/contrast adjustments.
- Undo/redo and non-destructive history where technically practical.
- PNG and JPEG export; preserve native editable project data.

**Basic design composition**
- Artboards/canvas sizes, text and vector shapes.
- Alignment, guides, spacing, grouping, and reusable local assets.
- Export selected artboard or full composition.
- Keep this intentionally smaller than a full desktop-publishing application.

### 4.2 Explicitly not V1

- Full video timeline/editor and professional color grading.
- Full multitrack DAW, mastering suite, or advanced audio restoration.
- Local image/video/audio generation models.
- Cloud collaboration, cloud storage, accounts, or remote rendering.
- Marketplace, public plugin store, or user-uploaded model marketplace.
- Guaranteed support for every codec, camera raw format, font, or plugin.

### 4.3 Later stages

- **V1.x:** improve image/design workflows from user feedback; add formats only after test coverage.
- **V2:** video workflow prototype using proxy media, timeline, audio tracks, effects, and export.
- **V3:** audio recording/editing/mixing module.
- **V4:** local AI model manager and narrowly scoped capabilities, each with model provenance, checksum, license, hardware estimate, and user-controlled download.
- **Later:** plugin ecosystem and cross-module automation after security isolation is proven.

A roadmap item is not a delivered feature. Mark a feature complete only after source code, tests, packaging, and a reproducible user workflow exist.

## 5. Technical feasibility and proposed architecture

### 5.1 Recommended direction

Because the first target is Windows only, the recommended starting candidate is:

- **Desktop shell:** C# with .NET 10 LTS and WPF.
- **Application core:** C# domain services, document model, project persistence, commands, undo/redo, and resource monitoring.
- **Rendering:** benchmark a 2D rendering approach such as Direct2D or Skia-based rendering before locking it.
- **Media processing:** isolated worker processes for expensive import, thumbnail, conversion, and future video/audio jobs.
- **Video engine candidate:** FFmpeg libraries or executable, subject to an explicit build-configuration and redistribution audit.
- **Local AI later:** runtime adapters rather than one hard-coded model provider; model metadata and license information are mandatory.

.NET 10 is an active LTS release with support listed through 14 November 2028 in Microsoft's support policy. This makes it a reasonable baseline for a new Windows-first prototype, but the project must keep its runtime patched.

Avalonia is a viable alternative if cross-platform desktop support becomes a real requirement; its framework is MIT-licensed. Qt is technically capable, but proprietary distribution requires careful LGPL compliance or a commercial license. Qt components do not all share the same license.

### 5.2 Architecture boundaries

1. **Shell:** navigation, project browser, commands, preferences, and global status.
2. **Project/document service:** versioned schema, atomic persistence, migrations, autosave, recovery.
3. **Media service:** import, metadata, validation, thumbnails, proxies, cache, relinking.
4. **Rendering service:** task queue, cancellation, progress, resource budget, deterministic output.
5. **History service:** command transactions, undo/redo, non-destructive operations.
6. **Resource service:** CPU, RAM, GPU, VRAM, storage, and model capability checks.
7. **Module adapters:** image/design now; video/audio/AI later, each behind stable interfaces.
8. **Worker boundary:** untrusted or crash-prone parsers and heavy processing should not take down the shell where practical.

Do not let one editor module reach into another module's internal UI state. Cross-module communication must use documented interfaces and versioned data contracts.

### 5.3 Project file strategy

Use a documented, versioned project container. It should contain:
- Manifest with schema version and application version.
- Document data for each supported module.
- References to imported media, with optional embedded copies where the user chooses.
- Asset metadata and color/profile settings.
- Recovery journal or safe snapshot metadata.

Requirements:
- Atomic write/replace; never overwrite the only valid project copy.
- Recovery test after forced process termination and simulated disk-full conditions.
- Clear handling of missing or moved files.
- Explicit import of assets; do not silently copy large media.
- Schema migration tests for every supported version.

### 5.4 Licensing and redistribution gates

The application's proprietary or Freemium plan does not automatically make every dependency safe to bundle.

- FFmpeg's licensing depends on the exact enabled components and build configuration. The official project explains that optional GPL components change the applicable obligations; use only a reviewed build and provide required notices/source access where applicable.
- GIMP, Krita, Kdenlive, Audacity, and OBS publish GPL-based licensing. Reusing code, plugins, assets, or binaries is not the same as merely using them as competing products. Do not copy code or bundle GPL components without a specific legal review.
- Create a software bill of materials (SBOM) and third-party notices before every public build.
- Fonts, codecs, sample packs, templates, plugins, model weights, and training datasets require separate provenance and license records.
- No asset enters the shipped product until its license and redistribution rights are documented.

This is an engineering compliance gate, not a substitute for legal advice.

## 6. Local-only privacy and security design

The local-only promise must be testable, not just a marketing sentence.

- Normal editing, saving, rendering, and local AI inference must work with the network disconnected.
- No analytics, silent crash upload, project upload, cloud backup, or remote inference.
- Updates and model downloads are separate user-initiated flows with visible source, size, checksum, and license.
- Add automated offline-network tests and inspect outbound connections in release acceptance.
- Parse imported files with limits on size, decompression, recursion, and execution.
- Plugins, if introduced, must have declared permissions and process isolation.
- Logs must not contain media contents, prompts, or sensitive filenames by default.
- A local recovery point must survive application crashes and interrupted writes.

## 7. Commercial model

### 7.1 Proposed model to validate

A local-first Freemium model is compatible with the product direction only if licensing does not create a required online dependency.

Possible model:
- Free core editing workflow.
- Paid Pro unlock using a signed license file that can be checked offline.
- Optional paid major-version upgrades or separately licensed expansion packs.
- No forced subscription check during editing.

An offline license file can be copied or shared more easily than an online-activated license. Treat that as a business trade-off, not a cryptographic problem that can be solved perfectly. Do not implement pricing or licensing infrastructure until willingness to pay is demonstrated.

### 7.2 Costs

The primary cost is engineering and maintenance, followed by Windows build infrastructure, testing hardware, code-signing certificates, support, and dependency/license compliance. Video and AI features may create substantial hardware and support costs. No reliable total development budget can be stated before the first prototype and hardware matrix exist.

## 8. Risks and mitigations

| Risk | Severity | Mitigation / release gate |
|---|---|---|
| Scope explosion across five major domains | Critical | V1 limited to image + basic design; later modules require separate approval gates |
| Poor performance on ordinary PCs | High | Benchmark representative low/mid/high hardware before freezing architecture |
| Project corruption or data loss | Critical | Atomic save, recovery journal, fault-injection tests, backup/restore tests |
| Codec and dependency licensing | High | Per-build SBOM, exact FFmpeg configuration review, legal review |
| Weak differentiation against free tools | High | User interviews and comparative task tests before large implementation |
| Local-only promise accidentally broken | Critical | Offline integration tests and outbound network audit |
| AI model licensing / model size | High | AI excluded from V1; model catalog with license, provenance, and resource metadata |
| Solo-maintainer support burden | High | Narrow supported formats and hardware matrix; collect opt-in local diagnostics |

## 9. Validation plan before major implementation

Run discovery with actual target users before investing in a multi-module architecture.

1. Interview at least 15 prospective beginner/student/independent creators. Ask them to show their current workflow, not just whether they like the idea.
2. Observe users completing a small poster/thumbnail task using their current tools.
3. Test a Vistora prototype on the same task. Compare completion, errors, learning friction, and export quality.
4. Ask what they would stop using, what they would keep, and whether privacy/offline operation changes their decision.
5. Run a price/willingness-to-pay test only after a working prototype is shown.

**Proposed validation gates (targets, not market facts):**
- At least 10 of 15 interviewees report a repeated workflow problem that Vistora addresses.
- At least 8 of 12 prototype testers complete the target task without developer intervention.
- No data-loss event in the acceptance suite.
- The supported low-end PC completes the agreed image/design workflow without crashes or unusable lag.
- A meaningful subset of testers chooses Vistora for a real repeat task after the test.

If the workflow advantage is not visible, narrow the product further rather than adding more modules.

## 10. Release acceptance checklist

- [ ] Installer, upgrade, uninstall, and clean-machine test.
- [ ] Offline launch and editing test.
- [ ] Import/export round-trip test for every supported format.
- [ ] Save, autosave, forced crash, and recovery test.
- [ ] Project schema migration test.
- [ ] Low-memory and low-disk-space behavior test.
- [ ] Large image, malformed file, and interrupted import tests.
- [ ] Keyboard/accessibility and display-scaling test.
- [ ] SBOM, dependency licenses, model/asset provenance, and notices.
- [ ] No hidden network traffic during normal editing.
- [ ] User documentation and known limitations published.

## 11. Open decisions

These must be decided from evidence, not assumptions:
1. Minimum supported Windows version.
2. Minimum supported RAM/GPU profile.
3. Whether V1 is raster-only first or includes the small design module in the same release.
4. Exact supported import/export formats.
5. Whether projects embed imported assets or reference them by default.
6. WPF versus another shell after a visual/performance prototype.
7. Whether the offline signed-license model is commercially acceptable.
8. Which video and audio engine licenses are acceptable before those modules begin.

## 12. Overall assessment

| Dimension | Assessment |
|---|---|
| Product vision clarity | Good |
| Differentiation | Plausible, unvalidated |
| Technical feasibility of narrow V1 | Good with benchmarks |
| Feasibility of all modules in one release | Poor |
| License/compliance complexity | High |
| Local-only promise | Achievable, must be continuously tested |
| Commercial viability | Unknown until user validation |
| Current implementation readiness | Bootstrap/specification only |

**Final recommendation:** Proceed with discovery and a small Windows image/design prototype. Do not start the full video, audio, and AI modules yet. Vistora becomes a credible project when the first end-to-end workflow is reliable, fast enough on the declared minimum PC, and demonstrably better for a defined group of users.

## Sources

- [GIMP FAQ and GPLv3+ licensing](https://www.gimp.org/docs/userfaq.html)
- [Krita application license and offline-use notes](https://krita.org/en/about/license/)
- [Kdenlive license and technology overview](https://kdenlive.org/about/)
- [Audacity license](https://manual.audacityteam.org/man/license.html)
- [OBS Studio license and product overview](https://obsproject.com/help)
- [FFmpeg legal and licensing guidance](https://ffmpeg.org/legal.html)
- [Microsoft .NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy)
- [Avalonia framework licensing FAQ](https://docs.avaloniaui.net/tools/faq)
- [Qt open-source licensing obligations](https://www.qt.io/development/open-source-lgpl-obligations)

Research snapshot: 1 January 2027. Links and license terms must be rechecked before shipping a binary.

# Test strategy

There is no application code yet. Planned test layers:

- Unit tests: project schemas, edit operations, color/math utilities, and serialization.
- Integration tests: import/save/reopen/recovery, media relinking, render queue, and model lifecycle.
- Offline tests: block outbound network access and verify editing and inference continue locally.
- Performance tests: documented sample media and representative hardware profiles.
- Packaging tests: clean Windows install, upgrade, uninstall, and user-data preservation.

Every release-critical workflow must have a reproducible test or a documented manual acceptance case.

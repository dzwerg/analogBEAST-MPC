## What and why

Add ANALOGBEAST by DATENZWERGS EDELSCHROTT, a six-voice subtractive polysynth with seven presets. Only catalog/plugins/analogbeast.json changes.

[Release v0.1.1](https://github.com/dzwerg/analogBEAST-MPC/releases/tag/v0.1.1) was tested by the author on MPC Live II (ARM32) with MPC OS 3.11. Test date unavailable. No ARM64 hardware test reported. The per-CPU installers were checked offline only. Both binaries, skins and presets match the tagged SDK package.

```text
python3 tools/catalog_check.py ANALOGBEAST-0.1.1-mpc-aarch64.zip --catalog
OK: analogbeast 0.1.1 (0 warnings)
python3 tools/catalog_check.py ANALOGBEAST-0.1.1-mpc-armv7.zip --catalog
OK: analogbeast 0.1.1 (0 warnings)
6b5c7e2d0e9aba7f5c76b2cb8ebc492d911273c25c25913dc77b434b71840e4d  ANALOGBEAST-0.1.1-mpc-aarch64.zip
42d61633f992bfd5918e81c1ee7560b93f736d6f21215c5b4fbdea76505c97ae  ANALOGBEAST-0.1.1-mpc-armv7.zip
```

## Checks

- [x] Offline package checks and tests/touch.py passed. No skin changes.
- [x] Hardware report in tested.json and release notes.
- [x] Both ZIPs pass catalog checks. Registry validation found zero problems.
- [x] Original artwork and plugin name. Screenshot pinned to v0.1.1.
- [x] Single entry with polysynth style and subtractive and polyphonic tags.
- [ ] Open from a topic branch with only the entry above.
- [x] Plugin README updated. No catalog documentation changes needed for a single listing.
- [x] No device identifiers, stock skins or SDK files added to the catalog.

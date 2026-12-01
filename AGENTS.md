# Theme compatibility

Keep `glass-theme.json` as the source palette for both installers. Grok Build
3.33.4 on macOS reads native themes from `Cursor/molten/themes` and selects
them through `molten/prefs.json`. Keep the original Cursor instructions in
[CURSOR-LEGACY.md](CURSOR-LEGACY.md). Verify appearance after a full relaunch
before adding a build to the compatibility statement.

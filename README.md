# Nord for Grok Build

Nord Polar Night for the Grok Build interface, formerly **Nord Theme for Cursor**.

**Verified on macOS with Grok Build 3.33.4.** Other builds are unverified. The original Cursor installer is legacy. It writes to Cursor’s editor database and can report success while Grok Build still displays its built-in dark theme.

## Install

Requires macOS, Python 3.8+, and a Grok Build profile. Launch Grok Build at least once, then fully quit it with Cmd+Q.

```sh
git clone https://github.com/willio/nord-theme-for-cursor.git
cd nord-theme-for-cursor
python3 grok-build.py install
```

Reopen Grok Build. In **Settings → Appearance**, confirm the selected theme reads **Nord** and the interface has the blue-gray Polar Night colors. Some builds hide custom theme choices in the picker.

The installer uses the same `glass-theme.json` palette as the original mod. It writes a native theme file under `~/Library/Application Support/Cursor/molten/themes` and pins Nord in that profile’s preferences. It disables editor theme sync and automatic light/dark switching to keep Nord selected. System high contrast follows your existing preference. The port applies the interface palette and does not bundle the Nord editor extension’s syntax rules.

## Uninstall

Fully quit Grok Build and run:

```sh
python3 grok-build.py uninstall
```

This removes the installed theme and restores the backed-up values when the settings still match what the installer set. Other preferences and custom themes are preserved.

## Original Cursor version

See the [legacy instructions and screenshots](CURSOR-LEGACY.md). The final Cursor-only revision is tagged `cursor-legacy`.

Nord is by [Arctic Ice Studio](https://github.com/nordtheme/nord). This independent mod is distributed under the [MIT license](LICENSE).

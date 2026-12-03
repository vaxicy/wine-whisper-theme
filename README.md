<p align="center">
  <img src="logo/logo128.png" width="128" alt="Wine Whisper Theme logo">
</p>

<h1 align="center">Wine Whisper Theme</h1>

<p align="center">
  A quiet solid-color Chrome theme pairing deep wine red, dusty rose and soft blush white.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/manifest-v3-401620" alt="Manifest V3">
  <img src="https://img.shields.io/badge/version-1.0.0-b88983" alt="Version 1.0.0">
  <img src="https://img.shields.io/badge/colors-only-f5ebe8" alt="Solid colors">
  <img src="https://img.shields.io/badge/license-non--commercial-8d3043" alt="Non-commercial license">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/vaxicy/wine-whisper-theme/main/store-assets/promo-1400x560.png" alt="Wine Whisper Theme promo" width="700">
</p>

## Overview

Wine Whisper is a dim room with a single lamp on: a deep wine frame, a dusty-rose toolbar, and a blush-white page. There is no artwork, no texture and no gradient anywhere — three colours and one ink, and the interface gets out of the way.

## Design Concept

The palette is one merlot ramp, ordered by depth:

| Color | Hex | RGB | Role |
|---|---|---|---|
| Deep Wine | `#401620` | 64, 22, 32 | Frame, text, icons |
| Merlot | `#8D3043` | 141, 48, 67 | Links, buttons |
| Dusty Rose | `#B88983` | 184, 137, 131 | Toolbar, active tab |
| Blush White | `#F5EBE8` | 245, 235, 232 | New Tab page, address bar |

Two choices hold it together:

1. **The frame carries the darkness** — `#401620` is the only very dark tone, so tab text, bookmarks and toolbar icons all invert to blush white, while the page keeps deep-wine ink on light ground (≈11:1).
2. **The accent stays inside the family** — links and buttons are merlot `#8D3043`, which clears ≈5:1 on blush white; no second hue is introduced.

Native Chrome wordmarks, controls and accents stay browser-controlled, so their tint may shift slightly between Chrome versions.

## Features

- Pure color, no wallpaper, no textures, no gradients
- Deep wine frame with a dusty-rose toolbar
- Deep wine ink on a blush-white page — ≈11:1 contrast
- Merlot links that stay inside the palette
- Transparent 128×128 wine goblet icon
- No scripts, no permissions, no data collection

## Screenshots

| Browser | Introduction |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/vaxicy/wine-whisper-theme/main/store-assets/screenshot-1-browser.png" width="420" alt="Wine Whisper new tab"> | <img src="https://raw.githubusercontent.com/vaxicy/wine-whisper-theme/main/store-assets/screenshot-2-introduction.png" width="420" alt="Wine Whisper palette"> |

## Installation

### Load unpacked (development)

1. Download or clone this repository.
2. Open `chrome://extensions` in Chrome.
3. Enable **Developer mode** in the top right.
4. Click **Load unpacked** and select this folder (`wine-whisper-theme`).
5. The theme is active immediately.

### Package for the Chrome Web Store

The upload zip contains `manifest.json` and `logo/logo128.png`:

```
wine-whisper-theme-1.0.0.zip
```

Upload that archive to the [Chrome Web Store developer dashboard](https://chrome.google.com/webstore/devconsole).

## Store listing copy

Suggested summary (also the manifest description):

> A quiet solid-color theme pairing deep wine red, dusty rose and soft blush white.

Suggested description:

> Wine Whisper is a quiet solid-color Chrome theme: a deep wine frame, a dusty-rose toolbar and a blush-white New Tab Page. Deep wine ink keeps tabs, bookmarks and icons easy to read. No wallpaper, no textures, no scripts, no permissions.

## Project structure

| File | Purpose |
|---|---|
| `manifest.json` | Theme definition (inlined `theme` field, solid colors only) |
| `logo/logo128.png` | 128×128 transparent store icon — a minimalist wine goblet |
| `store-assets/screenshot-1-browser.png` | Browser screenshot (1280×800) |
| `store-assets/screenshot-2-introduction.png` | Palette introduction (1280×800) |
| `store-assets/promo-1400x560.png` | Marquee promo tile |
| `store-assets/promo-440x280.png` | Small promo tile |
| `build-store.py` | Regenerate screenshots, promo tiles and the two zip variants (Pillow + Playwright) |
| `LICENSE` | Non-Commercial License (English / 中文) |

## Regenerating assets

```bash
py -3 build-store.py
```

`build-store.py` rebuilds the browser screenshot from the supplied raw capture, renders the introduction and promo tiles with Playwright, and writes both the upload and full-backup zips. It needs Pillow and Playwright with a local Chromium install.

The icon was generated with the built-in image tool: a minimalist burgundy wine goblet, merlot bowl and pale blush wine-surface curve, no text, transparent background. It is used only for theme identification and is not shown on the New Tab page.

## License

Wine Whisper Theme is released under the Non-Commercial License. See `LICENSE` for full text (English / 中文).

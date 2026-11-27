<p align="center">
  <img src="assets/brand/png/app-icon-256.png" width="112" alt="AIO Downloader">
</p>

<h1 align="center">AIO Downloader</h1>

<p align="center">
  <b>Every download. One place.</b><br>
  A fast, open-source download manager for Windows, macOS and Linux: files, videos, music,
  torrents and AI models in one app.
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-5e6ad2?style=flat-square"></a>
  <img alt="Platforms" src="https://img.shields.io/badge/Windows%20·%20macOS%20·%20Linux-18181b?style=flat-square">
  <img alt="Rust + Tauri" src="https://img.shields.io/badge/Rust%20%2B%20Tauri%202-52525b?style=flat-square">
</p>

<p align="center">
  <img src="docs/screenshots/main-dark.png" width="860" alt="AIO Downloader: download list with 16 live connections">
</p>

AIO Downloader splits every download into up to **32 parallel connections**, resumes after
crashes, sleep and pulled cables, and takes over downloads and videos from your browser.
No ads, no accounts, no telemetry.

> Based on [Prism](https://github.com/FortoGraphy/prism-download-manager) by Jan Sechovec
> (MIT). AIO Downloader is my own version of it, with its own name, identity and look.

## What's different from Prism

| | |
|---|---|
| 🎨 **Minimal design** | A quiet, professional look: neutral zinc greys, hairline borders, flat controls and one restrained indigo accent (`#5e6ad2`). No glows, colour pools or decorative gradients; status colours follow GitHub's palette. Dark and light themes. |
| 🔷 **New brand** | New name and a flat logo (three download streams merging into one arrow, white on indigo), app, tray and extension icons, generated from one script (`assets/brand/_build/build_brand.py`). |
| 🪪 **Own identity** | Own app id (`io.github.shabab239.aiodownloader`), native messaging host, extension ID, data folder and updater signing key, so it installs side by side with Prism and never updates itself into someone else's build. |
| 🧩 **Extension without a store** | Until the extension has a store listing, the in-app guide walks you through *Load unpacked* with the folder the app ships (one flag, `STORE_LISTED`, switches the store flow back on). |
| 🧹 **Clean repo** | No em dashes anywhere, upstream-only marketing, website and design files removed, version restarted at 1.0.0. |

## Features

| | |
|---|---|
| ⚡ **Multi-connection engine** | Up to 32 connections per file, kept busy until the last byte. Much faster on servers that throttle each connection. |
| 🔁 **Never start over** | Pause, close the laptop, lose power: it resumes where it stopped and checks the file on the server hasn't changed. |
| 🌐 **Browser integration** | Chrome, Edge, Brave, Opera, Vivaldi and Firefox. Click a link and the download opens in AIO Downloader. |
| 🎬 **Video & music** | YouTube and [1,800+ sites](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md) via yt-dlp: MP4 up to 8K/HDR or MP3 only, with subtitles, chapters and SponsorBlock. |
| 🧲 **Every protocol** | HTTP(S), FTP/FTPS, HLS and DASH streams, BitTorrent and magnet links. |
| 🤖 **AI models** | Download models from Hugging Face by name, link or search, with SHA-256 checks for every file. |
| 🗂 **Organised** | Categories, queues with schedules and speed limits, shut down when done, site grabber, batch downloads, clipboard monitor, convert and shrink tools. |
| 🌍 **12 languages** | English, Czech, German, Spanish, French, Italian, Indonesian, Russian, Turkish, Vietnamese, Simplified Chinese and Arabic. |

## Screenshots

| | |
|---|---|
| ![Light theme with the speed graph](docs/screenshots/main-light.png) | ![Settings: appearance](docs/screenshots/settings-appearance.png) |

## Download

Windows: get `AIO-Downloader_<version>_x64-setup.exe` from the
[Releases](https://github.com/shabab239/AIO-Downloader/releases) page (installs for the current
user, no admin rights needed). It is not code-signed yet: click *More info → Run anyway*. macOS
and Linux builds come from source (see below). Step by step:
[installation guide](docs/guide/installation.md).

## Browser extension

The extension is not in the Chrome Web Store yet, so it is loaded by hand (about a minute):

1. Open `chrome://extensions` (or `edge://extensions`, `brave://extensions`, ...).
2. Turn on **Developer mode**, click **Load unpacked**.
3. Pick the `chromium` folder that AIO Downloader shows in **Settings → Browser integration**.

AIO Downloader walks you through it on first start. Firefox and troubleshooting:
[browser extension guide](docs/guide/browser-extension.md).

## Build from source

Rust 1.88+ and Node.js 24. Full instructions in [BUILD.md](BUILD.md).

```bash
npm ci --prefix app && npm ci --prefix extension
npm run build --prefix extension
cd app && npm run tauri:dev     # the app with hot reload
npm run dev                     # just the UI in a browser, with a demo backend
```

Project layout: `crates/aiodl-engine` (download engine), `crates/aiodl-core` (manager, SQLite,
queues), `crates/aiodl-video` (yt-dlp/ffmpeg), `crates/aiodl-torrent`, `crates/aiodl-native-host`
(browser bridge), `app/` (Tauri 2 + React UI), `extension/` (MV3 browser extension). See
[ARCHITECTURE.md](ARCHITECTURE.md). Version numbers and `#issue` references in code comments from
before 1.0.0 refer to the upstream Prism project.

## Credits and license

MIT, see [LICENSE](LICENSE). AIO Downloader is based on
[Prism](https://github.com/FortoGraphy/prism-download-manager) by Jan Sechovec and the Prism
contributors, used under the MIT License. Third-party components and their licenses:
[THIRD_PARTY.md](THIRD_PARTY.md).

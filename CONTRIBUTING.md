# Contributing to AIO Downloader

Thanks for helping make AIO Downloader better! Bug reports, ideas, translations, docs and code are all
welcome.

## Ways to help

* ⭐ Star the repo and tell people about it - it genuinely helps.
* 🐞 [Report bugs](https://github.com/shabab239/AIO-Downloader/issues/new/choose) -
  Settings → Advanced → **Export diagnostics** gives us logs without anything private.
* 💡 Suggest features in [Discussions](https://github.com/shabab239/AIO-Downloader/discussions).
* 🧑‍💻 Send a pull request (see below).

## Development setup

Requirements and full build instructions: [BUILD.md](BUILD.md) (Windows, Linux) and
[docs/BUILD_MACOS.md](docs/BUILD_MACOS.md).

```bash
npm ci --prefix app && npm ci --prefix extension
cd app && npm run tauri:dev       # the app with hot reload
npm run dev                       # UI only, in a normal browser, with a demo backend
```

## Project map

| Path | What lives there |
|---|---|
| `crates/aiodl-engine` | Download engine: segmented HTTP/FTP, HLS/DASH, resume, speed limiter |
| `crates/aiodl-core` | App logic: download manager, SQLite, queues, scheduler, grabber, browser IPC |
| `crates/aiodl-video` | yt-dlp / ffmpeg / deno management, quality choices, muxing |
| `crates/aiodl-torrent` | BitTorrent / magnet support |
| `crates/aiodl-native-host` | Native messaging host (browser ↔ app) and browser registration |
| `crates/aiodl-testserver` | Configurable local HTTP server for tests and benchmarks |
| `app/` | React UI (`src/`) and the Tauri shell (`src-tauri/`) |
| `extension/` | Browser extension (Chromium + Firefox builds) |

Architecture overview: [ARCHITECTURE.md](ARCHITECTURE.md) · Design system:
[docs/design-system.md](docs/design-system.md).

## Before you open a PR

```bash
cargo test --workspace --exclude aiodl-app
cargo clippy --workspace --all-targets -- -D warnings
npm test --prefix app && npm run typecheck --prefix app
npm test --prefix extension && npm run typecheck --prefix extension
```

* Keep changes focused; one topic per PR.
* Match the surrounding code style (rustfmt / the existing TS style).
* UI changes: include before/after screenshots in dark and light themes.
* Engine changes: add a test against `aiodl-testserver` (throttling, drops, limits, …).

## Code of conduct

Be kind and constructive. Harassment or discrimination of any kind is not tolerated.

By contributing you agree that your contributions are licensed under the MIT License.

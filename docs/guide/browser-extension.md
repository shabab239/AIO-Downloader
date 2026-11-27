# Installing the AIO Downloader browser extension

The extension is what makes AIO Downloader feel like magic in the browser:

* clicking a download link opens AIO Downloader's **Download File** window instead of the browser's
  download bar (hold **Alt** while clicking to let the browser handle it),
* a **Download video** button appears over video players - choose **MP4 + quality** or
  **MP3**,
* right-click menu: *Download with AIO Downloader*, *Download all links / images / videos*,
* the toolbar popup lists every video and audio stream found on the page.

> The AIO Downloader **app must be installed first** - the extension talks to it through a small
> helper that the installer registers. AIO Downloader → **Settings → Browser integration** shows the
> status of every browser and repairs it with one click.

> **Easiest way:** AIO Downloader guides you through this on first start, and any time from
> **Settings → Browser integration**: it copies the address of the extensions page, shows the
> folder to load and turns green when the extension connects.

The extension is not in the Chrome Web Store or on Firefox Add-ons yet, so for now it is
loaded from the folder the app installs (or from the zip on the release page).

## Chrome, Edge, Brave, Opera, Vivaldi, Helium

1. Open the browser's extensions page: `chrome://extensions` (`edge://extensions`,
   `brave://extensions`, `opera://extensions`, `vivaldi://extensions`).
2. Turn on **Developer mode** (top right; in Edge it is in the left sidebar).
3. Click **Load unpacked** and pick the **`chromium`** folder. AIO Downloader → Settings →
   Browser integration shows the path and copies it for you; it is also in
   `aiodl-chromium.zip` on the
   [latest release](https://github.com/shabab239/AIO-Downloader/releases/latest) (unzip it into
   a folder that stays).
4. Pin the AIO Downloader icon: click the puzzle icon in the toolbar → pin **AIO Downloader**.
5. Click the AIO Downloader icon - it should say **Connected**.

A copy loaded this way doesn't update by itself: after an AIO Downloader update, click ↻ next to
AIO Downloader on the extensions page (the app reminds you when the extension is older than the
app). Its ID is always `kpanjdikedjbeembahggoojnahibfebk`, which is the one the helper allows.

## Firefox, Zen and Waterfox

Firefox keeps an extension added by hand only until it restarts, unless it is a Developer
Edition, Nightly or ESR (Firefox 140 or later):

* **Try it now (until restart):** open **`about:debugging#/runtime/this-firefox`** →
  **Load Temporary Add-on…** → pick `manifest.json` inside the **`firefox`** folder. AIO Downloader →
  Settings → Browser integration shows the folder (it's also in `aiodl-firefox.zip` on the
  [latest release](https://github.com/shabab239/AIO-Downloader/releases/latest)).
* **Permanent (Firefox Developer Edition / Nightly / ESR):** open `about:config`, set
  `xpinstall.signatures.required` to `false`, then open `about:addons` → gear icon →
  **Install Add-on From File…** → pick `aiodl-firefox.zip`.

## Already using IDM or another download manager?

Their browser extensions compete for the same downloads. Disable (or remove) the
*IDM Integration Module* or similar extensions in `chrome://extensions`, otherwise they may
grab downloads before AIO Downloader sees them. The same goes for the Prism extension, if you
had Prism installed: both answer the same links.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Popup says **Not connected** / *AIO Downloader isn't reachable* | Start AIO Downloader (it lives in the tray), then click **Retry** in the popup. Still failing → AIO Downloader → Settings → Browser integration → **Repair**, then restart the browser. |
| *Failed to start native messaging host* (Windows) while AIO Downloader runs and Browser integration is green | The browser couldn't start AIO Downloader's helper. Windows may lack the `ComSpec` variable, which Chrome needs to start any helper: run `setx ComSpec "%SystemRoot%\system32\cmd.exe"` in a terminal, then quit the browser completely and start it again. Chrome started with `--enable-logging --v=1` writes the reason to its log (search for `launch_context_win`). |
| Downloads still go to the browser | Make sure *Capture downloads* is on in the popup; check the file type is in Settings → File types (e.g. images are not captured by default); `blob:` downloads (some web apps) can't be handed over. |
| No **Download video** button | Hover the video; check *Show video button* in the extension options; reload the page after installing. |
| "Extension ID" mismatch in Browser integration | You loaded a modified copy. The helper allows `kpanjdikedjbeembahggoojnahibfebk`; a copy built with another key needs its ID in `AIODL_EXTENSION_IDS` and at registration (`--extension-id-chrome`). |
| Linux Flatpak/Snap browsers | Flatpak browsers can't run native helpers (browser limitation). Snap Firefox asks for permission once. Use a deb/rpm browser for full integration. |

## Building it yourself

`npm ci --prefix extension && npm run build --prefix extension` writes
`extension/build/chromium` and `extension/build/firefox` (plus the two zips). Load them as
above.

## Privacy

The extension sends a download's address, the page it came from, the browser's user agent
and that site's cookies **only to the AIO Downloader app on your own computer** (through native
messaging - no network, no servers, no analytics). This is what lets downloads that need
your login continue in AIO Downloader.

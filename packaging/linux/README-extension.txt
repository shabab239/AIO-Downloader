AIO Downloader browser extension
=======================

  Chrome / Edge / Brave / Opera / Vivaldi / Helium / Chromium
    Add it from the Chrome Web Store (it updates by itself):
    https://github.com/shabab239/AIO-Downloader#browser-extension
    Click "Add to Chrome" (Brave: "Add to Brave"), then "Add extension".
    Added AIO Downloader by hand before? Remove that copy on chrome://extensions first.

  Firefox / Zen (AIO Downloader isn't in Firefox Add-ons yet)
    about:debugging#/runtime/this-firefox -> "Load Temporary Add-on" -> manifest.json
    in the `firefox` folder AIO Downloader shows in Settings -> Browser integration:

      deb / rpm   /usr/lib/AIO-Downloader/extension
      AppImage    ~/.local/share/aio-downloader/extension (AIO Downloader copies it there: the AppImage's own
                  files move to a new place every time it starts)

    or aiodl-firefox.zip from the release page, unzipped into a folder that stays.

AIO Downloader registers its native messaging host automatically. Open AIO Downloader -> Settings ->
Browser integration to check the status or repair it with one click.

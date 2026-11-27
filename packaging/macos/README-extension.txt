First start of AIO Downloader
====================
AIO Downloader isn't notarized by Apple (that needs a paid developer account), so macOS blocks it
the first time. Allow it once: in Terminal run

    xattr -dr com.apple.quarantine /Applications/AIO-Downloader.app

or open AIO Downloader, then System Settings -> Privacy & Security -> "Open Anyway".

AIO Downloader browser extension
=======================

Chrome, Edge, Brave, Opera, Vivaldi, Helium: add it from the Chrome Web Store (it updates by itself):

    https://github.com/shabab239/AIO-Downloader#browser-extension

1. Open the link, click "Add to Chrome" (Brave: "Add to Brave"), then "Add extension".
   Edge first asks to allow extensions from other stores: click "Allow".
   Opera first offers its "Install Chrome Extensions" add-on: add it, then come back.
2. Pin the AIO Downloader icon (puzzle icon -> pin). It should say "Connected".

AIO Downloader walks you through this on first start, and any time in Settings -> Browser
integration. Added AIO Downloader by hand before (Developer mode -> Load unpacked)? Remove that copy
on chrome://extensions first: it doesn't update by itself.

Firefox and Zen (AIO Downloader isn't in Firefox Add-ons yet)
1. Open about:debugging#/runtime/this-firefox
2. "Load Temporary Add-on..." -> pick manifest.json in the folder AIO Downloader shows in
   Settings -> Browser integration (~/Library/Application Support/AIO-Downloader/extension/firefox).
   Firefox forgets temporary add-ons on restart.

#!/bin/sh
# AIO Downloader pre-remove: delete the system-wide native messaging manifests.
for f in /etc/opt/chrome/native-messaging-hosts/io.github.shabab239.aiodownloader.host.json \
         /etc/chromium/native-messaging-hosts/io.github.shabab239.aiodownloader.host.json \
         /etc/opt/edge/native-messaging-hosts/io.github.shabab239.aiodownloader.host.json \
         /usr/lib/mozilla/native-messaging-hosts/io.github.shabab239.aiodownloader.host.json \
         /usr/lib64/mozilla/native-messaging-hosts/io.github.shabab239.aiodownloader.host.json; do
  rm -f "$f"
done
exit 0

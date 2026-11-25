#!/usr/bin/env bash
# Copies the pi/ folder to the Raspberry Pi (~/pi).
# Run it from the macOS Terminal app: VS Code's terminal lacks the
# Local Network permission and gets "No route to host".
#
# Usage:  ./deploy.sh
#         PI_TARGET=user@host ./deploy.sh
set -euo pipefail

PI_TARGET="${PI_TARGET:-antoinechss@companion.local}"
cd "$(dirname "$0")"

# rsync only sends changed files and skips caches; fall back to scp if the Pi has no rsync
if rsync -av --exclude '__pycache__' pi/ "$PI_TARGET:~/pi/"; then
    echo "Deployed pi/ to $PI_TARGET:~/pi (rsync)"
else
    echo "rsync failed, falling back to scp"
    scp -r pi "$PI_TARGET:~/"
    echo "Deployed pi/ to $PI_TARGET:~/pi (scp)"
fi

#!/usr/bin/env bash
# Copy the WordPress widget assets into the public demo page so both stay identical.
set -euo pipefail
cd "$(dirname "$0")/.."
cp wordpress/techpro-intake/assets/intake.js wordpress/techpro-intake/assets/intake.css public/demo/law-intake/
echo "Synced intake assets to public/demo/law-intake/"

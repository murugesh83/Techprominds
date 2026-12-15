#!/usr/bin/env bash
# One-time setup on your Mac: sends the outreach emails by itself every weekday at 9:37 AM.
#
#   bash scripts/setup_mac_autosend.sh ~/Desktop/to_send.csv     # set up (or update the list)
#   bash scripts/setup_mac_autosend.sh --stop                    # stop sending
#   bash scripts/setup_mac_autosend.sh --status                  # see progress
#
# Your mailbox app password is kept in the Mac Keychain, never in a file.
# You get a Mac notification when a company replies; answer those yourself.
set -euo pipefail

LABEL="com.techprominds.outreach"
HOME_DIR="$HOME/TechproOutreach"   # outside Desktop/Documents so the background job is allowed to read it
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
LOG="$HOME/Library/Logs/techpro-outreach.log"
HERE="$(cd "$(dirname "$0")" && pwd)"

[[ "$(uname)" == "Darwin" ]] || { echo "Run this on your Mac."; exit 1; }

if [[ "${1:-}" == "--stop" ]]; then
  launchctl bootout "gui/$(id -u)" "$PLIST" 2>/dev/null || true
  rm -f "$PLIST"
  echo "Stopped. Your list and progress stay in $HOME_DIR."
  exit 0
fi
if [[ "${1:-}" == "--status" ]]; then
  [[ -f "$HOME_DIR/outreach_state.csv" ]] || { echo "Nothing sent yet."; exit 0; }
  echo "Companies by status:"; tail -n +2 "$HOME_DIR/outreach_state.csv" | awk -F, '{print $6}' | sort | uniq -c
  echo; echo "Last run:"; tail -n 15 "$LOG" 2>/dev/null || true
  exit 0
fi

CSV="${1:-}"
[[ -n "$CSV" && -f "$CSV" ]] || { echo "Usage: bash scripts/setup_mac_autosend.sh path/to/to_send.csv"; exit 1; }
command -v python3 >/dev/null || { echo "python3 is missing. Run: xcode-select --install"; exit 1; }
PY="$(command -v python3)"

mkdir -p "$HOME_DIR" "$(dirname "$PLIST")" "$(dirname "$LOG")"
cp "$HERE/send_outreach.py" "$HOME_DIR/send_outreach.py"
cp "$CSV" "$HOME_DIR/to_send.csv"
chmod 600 "$HOME_DIR/to_send.csv"

if grep -q "\[YOUR MAILING ADDRESS\]" "$HOME_DIR/to_send.csv"; then
  echo; echo "STOP: the emails still say [YOUR MAILING ADDRESS]. Make to_send.csv again with"
  echo "--address \"your postal address\", then rerun this setup."
  exit 1
fi

read -r -p "Mailbox to send from (e.g. you@techpromindus.com): " SMTP_USER
read -r -p "Name shown on emails [Murugesh, Techpro Minds]: " FROM_NAME
FROM_NAME="${FROM_NAME:-Murugesh, Techpro Minds}"
echo "Now paste the Zoho app password (Zoho: My Account > Security > App Passwords)."
echo "Typing is hidden. Press Enter after pasting, then again if asked to retype."
security add-generic-password -U -s techpro-outreach -a "$SMTP_USER" -w

echo "Checking the mailbox login…"
SMTP_USER="$SMTP_USER" "$PY" "$HOME_DIR/send_outreach.py" "$HOME_DIR/to_send.csv" --check

echo; echo "First batch preview:"
SMTP_USER="$SMTP_USER" "$PY" "$HOME_DIR/send_outreach.py" "$HOME_DIR/to_send.csv" --dry-run | head -n 8


xml() { printf '%s' "$1" | sed -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g'; }
{
  echo '<?xml version="1.0" encoding="UTF-8"?>'
  echo '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">'
  echo '<plist version="1.0"><dict>'
  echo "  <key>Label</key><string>$LABEL</string>"
  echo "  <key>ProgramArguments</key><array><string>$(xml "$PY")</string><string>$(xml "$HOME_DIR/send_outreach.py")</string><string>$(xml "$HOME_DIR/to_send.csv")</string></array>"
  echo "  <key>EnvironmentVariables</key><dict><key>SMTP_USER</key><string>$(xml "$SMTP_USER")</string><key>FROM_NAME</key><string>$(xml "$FROM_NAME")</string></dict>"
  echo "  <key>StartCalendarInterval</key><array>"
  for d in 1 2 3 4 5; do echo "    <dict><key>Weekday</key><integer>$d</integer><key>Hour</key><integer>9</integer><key>Minute</key><integer>37</integer></dict>"; done
  echo "  </array>"
  echo "  <key>StandardOutPath</key><string>$(xml "$LOG")</string><key>StandardErrorPath</key><string>$(xml "$LOG")</string>"
  echo '</dict></plist>'
} > "$PLIST"
plutil -lint "$PLIST" >/dev/null

launchctl bootout "gui/$(id -u)" "$PLIST" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"

echo
echo "Done. Your Mac now sends up to 20 emails every weekday at 9:37 AM (or when it wakes up)."
echo "  You'll get a notification when a company replies: answer it the same day."
echo "  Progress: bash scripts/setup_mac_autosend.sh --status"
echo "  Stop:     bash scripts/setup_mac_autosend.sh --stop"
echo "  Log:      $LOG"

#!/bin/bash
# Richtet Edge-Finder auf dem Mac Mini ein: einmal Geschichte laden, dann alle 15 Minuten laufen.
# Aufruf im Ordner edge-finder:  bash deploy/install_mac.sh
set -euo pipefail

DIR="$(cd "$(dirname "$0")/.." && pwd)"
PY="$(command -v python3)"
LABEL="com.jonah.edgefinder"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"

echo "Edge-Finder in: $DIR"
echo "Python: $PY ($("$PY" --version))"
mkdir -p "$DIR/data/logs" "$HOME/Library/LaunchAgents"

echo "1/3 Tests ..."
"$PY" -m unittest discover -s "$DIR/tests" >/dev/null 2>&1 && echo "   ok" || { echo "   Tests fehlgeschlagen, Abbruch"; exit 1; }

echo "2/3 Geschichte laden (Pegel 30 Tage, SMARD 12 Wochen, dauert 1-2 Minuten) ..."
(cd "$DIR/src" && EDGEFINDER_HOME="$DIR" "$PY" -m edgefinder backfill)

echo "3/3 Dauerbetrieb alle 15 Minuten einrichten ..."
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array><string>$PY</string><string>-m</string><string>edgefinder</string><string>run</string></array>
  <key>WorkingDirectory</key><string>$DIR/src</string>
  <key>EnvironmentVariables</key><dict><key>EDGEFINDER_HOME</key><string>$DIR</string></dict>
  <key>StartInterval</key><integer>900</integer>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>$DIR/data/logs/run.log</string>
  <key>StandardErrorPath</key><string>$DIR/data/logs/run.err</string>
</dict>
</plist>
EOF
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"
echo "Fertig. Status ansehen:  cd \"$DIR/src\" && python3 -m edgefinder status"
echo "Stoppen:                 launchctl unload \"$PLIST\""

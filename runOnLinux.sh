#!/usr/bin/env bash
set -e  # Beendet das Skript sofort, falls ein Schritt fehlschlägt

# 1. Zu startende Funktion auswählen
while true; do
    echo "Mit welcher Speziellen Funktion soll gearbeitet werden?"
    echo "1) Besselfunktion"
    echo "2) Gammafunktion"
    echo "3) Zetafunktion"
    echo "4) Gaußfunktion (Normalverteilung)"
    read -r -p "Auswahl (1-4): " auswahl || exit 1

    case "$auswahl" in
        1) skript="besselfunktion.py"; break ;;
        2) skript="gammafunktion.py"; break ;;
        3) skript="zetafunktion.py"; break ;;
        4) skript="gaussfunktion.py"; break ;;
        *) echo "Ungültige Auswahl. Bitte 1, 2, 3 oder 4 eingeben." >&2 ;;
    esac
done

# 2. Sicherstellen, dass python3-venv (und python3-tk für den Plot) unter Ubuntu installiert sind
if ! python3 -c "import venv, tkinter" >/dev/null 2>&1; then
    echo "Fehlende Systempakete werden installiert (Passwort erforderlich)..."
    sudo apt-get update && sudo apt-get install -y python3-venv python3-tk
fi

# 3. Virtuelle Umgebung erstellen, falls noch nicht vorhanden
if [ ! -d ".venv" ]; then
    echo "Erstelle virtuelle Umgebung (.venv)..."
    python3 -m venv .venv
fi

# 4. Virtuelle Umgebung für dieses Skript aktivieren
source .venv/bin/activate

# 5. Requirements installieren / abgleichen
echo "Prüfe und installiere Abhängigkeiten..."
python -m pip install --upgrade pip -q
python -m pip install -r requirements.txt -q

# 6. Ausgewähltes Python-Skript starten und alle übergebenen Parameter ("$@") durchreichen
echo "Starte $skript..."
python "$skript" "$@"

# 7. Deaktivieren (geschieht beim Skript-Ende auch automatisch)
deactivate

#!/data/data/com.termux/files/usr/bin/bash

clear
echo "=========================================="
echo "   DevVertex Global - SetCover Installer   "
echo "=========================================="

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPT_SRC="$REPO_DIR/setcover.py"
BIN_TARGET="$PREFIX/bin/setcover"

if [ ! -f "$SCRIPT_SRC" ]; then
    echo "[x] setcover.py not found in $REPO_DIR"
    exit 1
fi

echo "[*] Checking/installing Python and mutagen..."
if command -v pkg >/dev/null 2>&1; then
    pkg update -y && pkg install python -y
elif command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update -y && sudo apt-get install -y python3 python3-pip
fi

pip install -q mutagen

mkdir -p "$(dirname "$BIN_TARGET")"
cat << EOF > "$BIN_TARGET"
#!/usr/bin/env python3
import runpy
runpy.run_path("$SCRIPT_SRC", run_name="__main__")
EOF

chmod +x "$BIN_TARGET"

echo ""
echo "[✓] Setup complete! You can now run 'setcover' from any folder."

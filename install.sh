#!/data/data/com.termux/files/usr/bin/bash

clear
echo "=========================================="
echo "   DevVertex Global - SetCover Installer   "
echo "=========================================="

SCRIPT_SRC="/sdcard/DevVertex/setcover.py"
BIN_TARGET="$PREFIX/bin/setcover"

if [ ! -f "$SCRIPT_SRC" ]; then
    echo "[x] $SCRIPT_SRC পাওয়া যায়নি! আগে setcover.py ফাইলটি ওই ফোল্ডারে রাখুন।"
    exit 1
fi

echo "[*] Python ও mutagen চেক/ইনস্টল করা হচ্ছে..."
pkg update -y && pkg install python -y
pip install -q mutagen

echo "[*] গ্লোবাল কমান্ড 'setcover' তৈরি করা হচ্ছে..."
cat << EOF > "$BIN_TARGET"
#!/data/data/com.termux/files/usr/bin/env python3
import runpy
runpy.run_path("$SCRIPT_SRC", run_name="__main__")
EOF

chmod +x "$BIN_TARGET"

echo ""
echo "[✓] সব সেটআপ সম্পন্ন! এখন যেকোনো ফোল্ডারে গিয়ে শুধু 'setcover' লিখলেই চলবে।"

#!/bin/zsh
cd "$(dirname "$0")"
LAN_IP=$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null || ifconfig | awk '/inet / && $2 != "127.0.0.1" {print $2; exit}')
echo "=========================================="
echo " 📱 スマホからアクセスするURL（同じWi-Fiで開いてください）:"
echo "    http://${LAN_IP}:8502"
echo " 💻 MacからアクセスするURL:"
echo "    http://localhost:8502"
echo "=========================================="
streamlit run app.py --server.address 0.0.0.0 --server.port 8502

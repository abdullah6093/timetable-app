#!/bin/bash
echo "=== AutoSchedule Backend Setup ==="
cd "$(dirname "$0")/backend"

echo "[1/2] Installing dependencies..."
pip install -r requirements.txt

echo "[2/2] Starting Flask server on http://localhost:5000"
python app.py

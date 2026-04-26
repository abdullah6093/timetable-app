#!/bin/bash
echo "=== AutoSchedule Frontend Setup ==="
cd "$(dirname "$0")/frontend"

echo "[1/2] Installing Node dependencies..."
npm install

echo "[2/2] Starting React dev server on http://localhost:3000"
npm start

#!/bin/bash

echo "🚀 Starting Test API Server..."
echo "📦 Installing dependencies..."

pip install -r requirements.txt

echo "🔥 Starting Flask server..."
python app.py
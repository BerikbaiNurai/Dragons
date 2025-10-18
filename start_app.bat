@echo off
cd /d "C:\Users\Alser\OneDrive\Документы\2 course AlmaU\Back-End"
python -c "import sys; sys.path.insert(0, '.'); import uvicorn; from app.main import app; uvicorn.run(app, host='127.0.0.1', port=8000, reload=True)"
pause





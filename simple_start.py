import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import uvicorn
    from app.main import app
    
    print("=" * 50)
    print("Запуск сервера MOON")
    print("=" * 50)
    print(f"Рабочая директория: {os.getcwd()}")
    print("Сервер будет доступен по адресу: http://127.0.0.1:8000")
    print("Для остановки нажмите Ctrl+C")
    print("=" * 50)
    
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
    
except Exception as e:
    print(f"Ошибка запуска: {e}")
    sys.exit(1)


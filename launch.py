import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

try:
    import uvicorn
    from app.main import app
    
    print("Запуск сервера...")
    print("Сервер будет доступен по адресу: http://127.0.0.1:8000")
    print("Для остановки нажмите Ctrl+C")
    
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
    
except ImportError as e:
    print(f"Ошибка импорта: {e}")
    print("Убедитесь, что все зависимости установлены:")
    print("pip install fastapi uvicorn jinja2 python-multipart sqlmodel passlib itsdangerous")
except Exception as e:
    print(f"Ошибка запуска: {e}")

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("Проверка импортов...")

try:
    print("1. Импорт FastAPI...")
    import fastapi
    print("   ✓ FastAPI импортирован")
    
    print("2. Импорт uvicorn...")
    import uvicorn
    print("   ✓ uvicorn импортирован")
    
    print("3. Импорт app.main...")
    from app.main import app
    print("   ✓ app.main импортирован")
    
    print("4. Импорт моделей...")
    from app.models import Service, Booking, User
    print("   ✓ модели импортированы")
    
    print("5. Импорт базы данных...")
    from app.db import get_session, init_db, seed_services
    print("   ✓ база данных импортирована")
    
    print("\nВсе импорты успешны!")
    print("Запуск сервера...")
    
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
    
except ImportError as e:
    print(f"Ошибка импорта: {e}")
    print("Установите зависимости: pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"Ошибка: {e}")
    sys.exit(1)


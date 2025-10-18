import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

print(f"Текущая директория: {current_dir}")

try:
    if not os.path.exists("app"):
        print("ОШИБКА: Папка 'app' не найдена!")
        print("Убедитесь, что вы находитесь в корневой директории проекта")
        sys.exit(1)
    
    print("Импорт модулей...")
    from app.main import app
    import uvicorn
    
    print("✓ Все модули импортированы успешно")
    print("\n" + "="*50)
    print("🚀 ЗАПУСК СЕРВЕРА MOON")
    print("="*50)
    print("Сервер будет доступен по адресу: http://127.0.0.1:8000")
    print("Для остановки нажмите Ctrl+C")
    print("="*50)
    
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
    
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("Установите зависимости: pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"❌ Ошибка: {e}")
    sys.exit(1)


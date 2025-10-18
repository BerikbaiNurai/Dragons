import sys
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

print(f"Текущая директория: {current_dir}")
print(f"Содержимое директории:")
for item in os.listdir(current_dir):
    print(f"  - {item}")

print("\nПроверка импортов...")

try:
    print("1. Проверка существования папки app...")
    if os.path.exists("app"):
        print("   ✓ Папка app найдена")
    else:
        print("   ❌ Папка app не найдена!")
        sys.exit(1)
    
    print("2. Проверка файлов в папке app...")
    app_files = os.listdir("app")
    print(f"   Файлы в app: {app_files}")
    
    print("3. Импорт app.main...")
    from app.main import app
    print("   ✓ app.main импортирован успешно")
    
    print("4. Импорт uvicorn...")
    import uvicorn
    print("   ✓ uvicorn импортирован успешно")
    
    print("\n" + "="*50)
    print("🚀 ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ!")
    print("="*50)
    print("Запуск сервера...")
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
    import traceback
    traceback.print_exc()
    sys.exit(1)


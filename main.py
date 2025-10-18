import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

if __name__ == "__main__":
    try:
        from app.main import app
        import uvicorn
        
        print("="*50)
        print("ЗАПУСК СЕРВЕРА MOON SALON")
        print("="*50)
        print("Сервер: http://127.0.0.1:8000")
        print("Для остановки: Ctrl+C")
        print("="*50)
        
        uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
        
    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


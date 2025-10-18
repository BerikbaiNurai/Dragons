#!/usr/bin/env python3
"""
Скрипт для обновления изображений в базе данных на локальные фотографии
"""

import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.db import engine
from app.models import Service
from sqlmodel import Session, select

def update_images():
    """Обновляет изображения в базе данных на локальные фотографии"""
    
    # Маппинг услуг на локальные фотографии
    image_mapping = {
        "Классическая стрижка": "/static/img/photo1.jpg",
        "Вечерняя укладка": "/static/img/photo2.jpg", 
        "Маникюр гель": "/static/img/photo3.jpg",
        "Чистка лица": "/static/img/photo4.jpg",
        "Расслабляющий массаж": "/static/img/photo5.jpg",
        "Свадебный макияж": "/static/img/photo6.jpg",
    }
    
    with Session(engine) as session:
        # Получаем все услуги
        services = session.exec(select(Service)).all()
        
        updated_count = 0
        for service in services:
            if service.title in image_mapping:
                old_image = service.image
                service.image = image_mapping[service.title]
                print(f"✅ Обновлено: {service.title}")
                print(f"   Было: {old_image}")
                print(f"   Стало: {service.image}")
                updated_count += 1
            else:
                print(f"⚠️  Не найдено изображение для: {service.title}")
        
        # Сохраняем изменения
        session.commit()
        print(f"\n🎉 Обновлено {updated_count} изображений!")

if __name__ == "__main__":
    print("🖼️  Обновление изображений в базе данных...")
    update_images()
    print("✅ Готово!")

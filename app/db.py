from sqlmodel import SQLModel, create_engine, Session, select
from typing import Optional
import os


DB_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
connect_args = {"check_same_thread": False} if DB_URL.startswith("sqlite") else {}
engine = create_engine(DB_URL, connect_args=connect_args, echo=False)


def get_session() -> Session:
    with Session(engine) as session:
        yield session


def init_db() -> None:
    from . import models
    SQLModel.metadata.create_all(engine)


def seed_services() -> None:
    from .models import Service
    with Session(engine) as session:
        count = session.exec(select(Service)).first()
        if count is not None:
            return
        data = [
            {"title": "Классическая стрижка", "price": 8000, "category": "Hair", "img": "/static/img/photo1.jpg"},
            {"title": "Вечерняя укладка", "price": 12000, "category": "Hair", "img": "/static/img/photo2.jpg"},
            {"title": "Маникюр гель", "price": 9000, "category": "Nail", "img": "/static/img/photo3.jpg"},
            {"title": "Чистка лица", "price": 11000, "category": "Skin", "img": "/static/img/photo4.jpg"},
            {"title": "Расслабляющий массаж", "price": 15000, "category": "Body", "img": "/static/img/photo5.jpg"},
            {"title": "Свадебный макияж", "price": 20000, "category": "Make up", "img": "/static/img/photo6.jpg"},
        ]
        for idx, item in enumerate(data, start=1):
            session.add(
                Service(
                    title=item["title"],
                    price=item["price"],
                    category=item["category"],
                    image=item.get("img", "/static/img/placeholder.svg"),
                )
            )
        session.commit()


def localize_and_attach_images() -> None:
    from .models import Service
    mapping = {
        "Classic Haircut": ("Классическая стрижка", "img/photo1.jpg"),
        "Evening Hairstyle": ("Вечерняя укладка", "https://images.unsplash.com/photo-1516397281156-ca07cf9746fc?w=1200&q=80"),
        "Manicure Gel": ("Маникюр гель", "https://images.unsplash.com/photo-1519014816548-bf5fe059798b?w=1200&q=80"),
        "Face Cleansing": ("Чистка лица", "https://images.unsplash.com/photo-1542831371-d531d36971e6?w=1200&q=80"),
        "Relax Massage": ("Расслабляющий массаж", "https://images.unsplash.com/photo-1556229010-aa3f7ff66b6f?w=1200&q=80"),
        "Wedding Make Up": ("Свадебный макияж", "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=1200&q=80"),
    }
    with Session(engine) as session:
        services = session.exec(select(Service)).all()
        changed = False
        for s in services:
            if s.title in mapping:
                ru_title, img = mapping[s.title]
                if s.title != ru_title or (s.image or "").endswith("placeholder.svg"):
                    s.title = ru_title
                    s.image = img
                    changed = True
            elif (s.image or "").endswith("placeholder.svg"):
                s.image = "/static/img/photo1.svg"
                changed = True
        if changed:
            session.commit()




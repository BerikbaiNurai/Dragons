from fastapi import FastAPI, Request, HTTPException, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import FileResponse
from datetime import datetime
import os
import uvicorn
from typing import List, Dict, Optional
from sqlmodel import Session, select

from .db import get_session, init_db, seed_services, localize_and_attach_images
from .models import Service, Booking, User
from .auth import hash_password, verify_password, create_session_token, get_user_id_from_request


app = FastAPI(title="Moon")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
templates.env.globals["now"] = datetime.now


def resolve_image(local_path: str, fallback_url: str) -> str:
    if local_path.startswith("/static/"):
        fs_path = local_path.lstrip("/")
        if os.path.exists(fs_path):
            return local_path
    return fallback_url
@app.get("/favicon.ico")
async def favicon() -> FileResponse:
    return FileResponse("static/img/placeholder.svg")


@app.on_event("startup")
def on_startup() -> None:
    try:
        init_db()
        seed_services()
        localize_and_attach_images()
    except Exception as exc:
        print(f"[startup] DB init/seed failed: {exc}")

@app.get("/", response_class=HTMLResponse)
async def root(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("home.html", {"request": request, "title": "Home"})


SERVICES: List[Dict] = [
    {
        "id": 1,
        "title": "Classic Haircut",
        "price": 8000,
        "category": "Hair",
        "image": resolve_image(
            "/static/img/beauty1.jpg",
            "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=1200&q=80",
        ),
    },
    {
        "id": 2,
        "title": "Evening Hairstyle",
        "price": 12000,
        "category": "Hair",
        "image": resolve_image(
            "/static/img/beauty2.jpg",
            "https://images.unsplash.com/photo-1516397281156-ca07cf9746fc?w=1200&q=80",
        ),
    },
    {
        "id": 3,
        "title": "Manicure Gel",
        "price": 9000,
        "category": "Nail",
        "image": resolve_image(
            "/static/img/beauty3.jpg",
            "https://images.unsplash.com/photo-1519014816548-bf5fe059798b?w=1200&q=80",
        ),
    },
    {
        "id": 4,
        "title": "Face Cleansing",
        "price": 11000,
        "category": "Skin",
        "image": resolve_image(
            "/static/img/beauty4.jpg",
            "https://images.unsplash.com/photo-1542831371-d531d36971e6?w=1200&q=80",
        ),
    },
    {
        "id": 5,
        "title": "Relax Massage",
        "price": 15000,
        "category": "Body",
        "image": resolve_image(
            "/static/img/beauty5.jpg",
            "https://images.unsplash.com/photo-1556229010-aa3f7ff66b6f?w=1200&q=80",
        ),
    },
    {
        "id": 6,
        "title": "Wedding Make Up",
        "price": 20000,
        "category": "Make up",
        "image": resolve_image(
            "/static/img/beauty6.jpg",
            "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=1200&q=80",
        ),
    },
]


def get_categories() -> List[str]:
    base = sorted({s["category"] for s in SERVICES})
    return ["All"] + base


@app.get("/catalog", response_class=HTMLResponse)
async def catalog(
    request: Request,
    category: Optional[str] = None,
    q: Optional[str] = None,
    sort: Optional[str] = None,
    page: int = 1,
    per_page: int = 6,
    session: Session = Depends(get_session),
) -> HTMLResponse:
    category_labels = {
        "All": "Все",
        "Hair": "Волосы",
        "Body": "Тело",
        "Nail": "Ногти",
        "Skin": "Кожа",
        "Make up": "Макияж",
    }
    query = select(Service)
    if category and category != "All":
        query = query.where(Service.category == category)
    if q:
        query = query.where(Service.title.contains(q))
    if sort == "price_asc":
        query = query.order_by(Service.price.asc())
    elif sort == "price_desc":
        query = query.order_by(Service.price.desc())

    services = session.exec(query).all()
    total = len(services)
    start = (page - 1) * per_page
    end = start + per_page
    items = services[start:end]

    description_by_title = {
        "Classic Haircut": "Стрижка и укладка. Индивидуальный подбор формы.",
        "Классическая стрижка": "Стрижка и укладка. Индивидуальный подбор формы.",
        "Evening Hairstyle": "Праздничная укладка. Фиксация на весь день.",
        "Вечерняя укладка": "Праздничная укладка. Фиксация на весь день.",
        "Manicure Gel": "Гигиенический маникюр и покрытие гель‑лаком.",
        "Маникюр гель": "Гигиенический маникюр и покрытие гель‑лаком.",
        "Face Cleansing": "Деликатная чистка и уход за кожей лица.",
        "Чистка лица": "Деликатная чистка и уход за кожей лица.",
        "Relax Massage": "Расслабляющий массаж для снятия напряжения.",
        "Расслабляющий массаж": "Расслабляющий массаж для снятия напряжения.",
        "Wedding Make Up": "Невестам: стойкий макияж и естественный образ.",
        "Свадебный макияж": "Невестам: стойкий макияж и естественный образ.",
    }
    descriptions = {s.id: description_by_title.get(s.title, "Профессиональный сервис. Онлайн‑запись.") for s in items}

    cats_raw = ["All"] + sorted({s.category for s in session.exec(select(Service)).all()})
    cats = [{"value": c, "label": category_labels.get(c, c)} for c in cats_raw]
    return templates.TemplateResponse(
        "catalog.html",
        {
            "request": request,
            "categories": cats,
            "active_category": category or "All",
            "items": items,
            "descriptions": descriptions,
            "title": "Каталог",
            "q": q or "",
            "sort": sort or "",
            "page": page,
            "per_page": per_page,
            "total": total,
        },
    )


@app.get("/service", response_class=HTMLResponse)
async def service(request: Request, id: int, session: Session = Depends(get_session)) -> HTMLResponse:
    service_item = session.get(Service, id)
    if not service_item:
        raise HTTPException(status_code=404, detail="Service not found")

    master = {
        "name": "Фариза Алиайдарова",
        "role": "Топ • мастер",
        "phone": "+7 777 000 00 00",
        "insta": "@moon.top.master",
        "avatar": resolve_image(
            "/static/img/avatar.jpg",
            "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=300&q=80",
        ),
    }
    works = [service_item.image] * 6
    styles = [
        {"name": service_item.title, "price": service_item.price},
        {"name": "Consultation", "price": 0},
    ]
    return templates.TemplateResponse(
        "service.html",
        {
            "request": request,
            "master": master,
            "works": works,
            "styles": styles,
            "title": service_item.title,
            "service": service_item,
        },
    )


@app.post("/book")
async def book(
    request: Request,
    service_id: int = Form(...),
    full_name: str = Form(...),
    phone: str = Form(...),
    time_slot: str = Form(...),
    session: Session = Depends(get_session),
) -> Response:
    booking = Booking(
        user_id=0,
        service_id=service_id,
        full_name=full_name.strip(),
        phone=phone.strip(),
        time_slot=time_slot.strip(),
    )
    session.add(booking)
    session.commit()
    return RedirectResponse(url=f"/service?id={service_id}", status_code=303)


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("about.html", {"request": request, "title": "О нас"})


@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("contact.html", {"request": request, "title": "Контакты"})


@app.get("/admin/bookings", response_class=HTMLResponse)
async def admin_bookings(request: Request, session: Session = Depends(get_session)) -> HTMLResponse:
    bookings = session.exec(select(Booking).order_by(Booking.created_at.desc())).all()
    
    bookings_with_services = []
    for booking in bookings:
        service = session.get(Service, booking.service_id)
        bookings_with_services.append({
            "booking": booking,
            "service": service
        })
    
    return templates.TemplateResponse("admin_bookings.html", {
        "request": request, 
        "title": "Управление записями",
        "bookings": bookings_with_services
    })



if __name__ == "__main__":
    init_db()
    seed_services()
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
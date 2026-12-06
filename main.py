from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import random
import string

from database import SessionLocal, engine
from models import UrlItem, Base
from schemas import UrlCreate, UrlResponse

app = FastAPI()

Base.metadata.create_all(bind=engine)

# Зависимость для получения сессии БД
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Сервис коротких ссылок работает"}

@app.post("/shorten", response_model=UrlResponse)
def shorten_url(url_data: UrlCreate, db: Session = Depends(get_db)):
    # Генерируем случайный код
    short_code = "".join(random.choices(string.ascii_letters + string.digits, k=6))
    
    # Создаем объект и сохраняем в БД
    new_link = UrlItem(original_url=url_data.original_url, short_code=short_code)
    db.add(new_link)
    db.commit()
    db.refresh(new_link)
    
    return {"short_url": short_code, "original_url": url_data.original_url}

@app.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    # Ищем ссылку
    link = db.query(UrlItem).filter(UrlItem.short_code == short_code).first()
    
    if link is None:
        raise HTTPException(status_code=404, detail="Ссылка не найдена")
        
    # Возвращаем словарь без RedirectResponse чтобы ради фронтендеров
    return {"original_url": link.original_url}
import logging
from fastapi.responses import RedirectResponse
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import random
import string

from database import SessionLocal, engine
from models import UrlItem, Base
from schemas import UrlCreate, UrlResponse
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger=logging.getLogger(__name__)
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
    logger.info(f'Создана короткая ссылка: {short_code} для {url_data.original_url}')
    return {"short_url": short_code, "original_url": url_data.original_url}

@app.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    link = db.query(UrlItem).filter(UrlItem.short_code == short_code).first()
    if not link:
        raise HTTPException(status_code=404, detail="Не найдено")
    return RedirectResponse(url=link.original_url)

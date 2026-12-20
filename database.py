from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Подключение к Postgresql (нужно заменить это на свой пароль)
engine = create_engine("postgresql://postgres:ТВОЙ_ПАРОЛЬ@localhost:5432/shortener")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

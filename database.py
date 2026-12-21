from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# надо заменить PASSWORD на свой пароль
engine = create_engine("postgresql://postgres:PASSWORD@localhost:5432/shortener")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

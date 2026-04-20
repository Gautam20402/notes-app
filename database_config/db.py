from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from services.settings import settings

Base = declarative_base()

engine = create_engine(url = settings.db_link)

Localsession = sessionmaker(bind=engine)

def get_db():
    db = Localsession()
    try:
        yield db
    finally:
        db.close()
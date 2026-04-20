from fastapi import FastAPI
from database_config.db import engine, Base
from routes.notes_routes import notes_routes
from routes.user_routes import user_routes


Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(notes_routes)
app.include_router(user_routes)

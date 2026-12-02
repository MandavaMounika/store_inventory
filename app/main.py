from fastapi import FastAPI
from app.database import engine, Base
from app.models import Product

Base.metadata.create_all(bind=engine)
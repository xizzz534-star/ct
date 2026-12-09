#!/usr/bin/env python3
"""
КофеТочка API – FastAPI приложение для сети кофеен.
Читает данные из data.json.
"""
import json
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="КофеТочка API",
    description="API для сети кофеен",
    version="2.0"
)

# CORS для обращений с сайта
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Загрузка данных
DATA_FILE = "/opt/coffee/data.json"

def load_data():
    """Загружает данные из JSON."""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Ошибка загрузки данных: {e}")
    
    # Fallback: встроенные данные
    return {
        "cafes": [
            {"id": 1, "name": "КофеТочка Центр", "address": "Москва, ул. Тверская, 15", "phone": "+7 (495) 123-45-67", "hours": "08:00 - 22:00"},
            {"id": 2, "name": "КофеТочка Парк", "address": "Москва, ул. Ленина, 42", "phone": "+7 (495) 234-56-78", "hours": "09:00 - 21:00"},
        ],
        "menu": [
            {"id": 1, "name": "Эспрессо", "category": "coffee", "price": 120, "description": "Классический эспрессо 30 мл"},
            {"id": 2, "name": "Капучино", "category": "coffee", "price": 180, "description": "Эспрессо с молочной пеной 250 мл"},
        ]
    }

data = load_data()

@app.get("/health")
async def health():
    """Проверка здоровья API."""
    return {
        "status": "ok",
        "service": "КофеТочка API",
        "version": "2.0"
    }

@app.get("/menu")
async def menu():
    """Получить меню."""
    return data.get("menu", [])

@app.get("/shops")
async def shops():
    """Получить список кафе."""
    return data.get("cafes", [])

@app.get("/docs")
async def docs_redirect():
    """Редирект на документацию (обработка конфликта с /docs)."""
    return {"docs": "/docs", "openapi": "/openapi.json"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")

from fastapi import FastAPI

app = FastAPI(title="КофеТочка API", version="2.0")

MENU = [
    {"name": "Эспрессо", "category": "Кофе", "price": 150, "description": "Классический крепкий шот на свежей обжарке"},
    {"name": "Американо", "category": "Кофе", "price": 170, "description": "Эспрессо с горячей водой, мягкий вкус"},
    {"name": "Капучино", "category": "Кофе", "price": 220, "description": "Эспрессо, молоко и плотная молочная пенка"},
    {"name": "Латте", "category": "Кофе", "price": 250, "description": "Нежный кофе с большим количеством молока"},
    {"name": "Флэт уайт", "category": "Кофе", "price": 260, "description": "Двойной эспрессо с бархатным молоком"},
    {"name": "Раф", "category": "Кофе", "price": 290, "description": "Сливки, ваниль и эспрессо"},
    {"name": "Какао", "category": "Не кофе", "price": 210, "description": "Густое какао на молоке"},
    {"name": "Чай", "category": "Не кофе", "price": 160, "description": "Листовой чай на выбор"},
    {"name": "Круассан", "category": "Десерты", "price": 140, "description": "Свежая выпечка каждое утро"},
    {"name": "Чизкейк", "category": "Десерты", "price": 260, "description": "Нежный сливочный Нью-Йорк"},
    {"name": "Маффин", "category": "Десерты", "price": 150, "description": "Шоколадный с ореховой крошкой"},
    {"name": "Сэндвич", "category": "Еда", "price": 280, "description": "С индейкой, сыром и овощами"},
]

SHOPS = [
    {"name": "КофеТочка Центр", "address": "ул. Центральная, 12", "hours": "08:00–22:00"},
    {"name": "КофеТочка Парк", "address": "Парковая аллея, 3", "hours": "08:00–22:00"},
    {"name": "КофеТочка Вокзал", "address": "Привокзальная пл., 1", "hours": "07:00–23:00"},
    {"name": "КофеТочка Университет", "address": "пр. Науки, 25", "hours": "08:00–21:00"},
    {"name": "КофеТочка Набережная", "address": "Набережная, 7", "hours": "09:00–23:00"},
    {"name": "КофеТочка Бизнес-центр", "address": "ул. Деловая, 40", "hours": "07:30–20:00"},
]


@app.get("/")
def root():
    return {"service": "КофеТочка API", "version": "2.0", "shops": len(SHOPS), "menu_items": len(MENU)}


@app.get("/menu")
def menu():
    return MENU


@app.get("/shops")
def shops():
    return SHOPS


@app.get("/health")
def health():
    return {"status": "ok"}

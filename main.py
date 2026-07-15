from fastapi import FastAPI

app = FastAPI()

# Переменная со списком пользователей внутри main.py
USERS_DB = [
    {"id": 1, "name": "Алексей", "role": "admin"},
    {"id": 2, "name": "Мария", "role": "user"},
    {"id": 3, "name": "Иван", "role": "user"}
]

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

# Эндпоинт для получения списка всех пользователей
@app.get("/users")
def get_users():
    return USERS_DB

# Эндпоинт для получения количества пользователей
@app.get("/users_count")
def get_users_count():
    return {"count": len(USERS_DB)}

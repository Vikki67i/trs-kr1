from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from models import User  # импортируем модель
from pydantic import BaseModel

# список для хранения отзывов
feedbacks = []

class Feedback(BaseModel):
    name: str
    message: str

app = FastAPI()

# HTML маршрут (1.2)
@app.get("/", response_class=HTMLResponse)
def read_html():
    with open("index.html", "r", encoding="utf-8") as file:
        return file.read()

# создаём экземпляр пользователя
user = User(
    name="Виктория Хасанова",
    id=1
)

# новый маршрут /users
@app.get("/users")
def get_user():
    return user
@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)  # сохраняем отзыв
    return {"message": f"Feedback received. Thank you, {feedback.name}."}
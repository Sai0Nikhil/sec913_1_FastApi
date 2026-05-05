from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import psycopg2

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB CONNECTION
conn = psycopg2.connect(
    host="localhost",
    database="TaskHub2",
    user="postgres",
    password="admin123"   # change this
)

cursor = conn.cursor()

# MODEL
class User(BaseModel):
    username: str
    password: str


# REGISTER
@app.post("/add_user")
def add_user(data: User):
    try:
        cursor.execute(
            "INSERT INTO users (username, password, role, pending_task) VALUES (%s, %s, %s, %s)",
            (data.username, data.password, 2, 0)
        )
        conn.commit()
        return {"message": "User added successfully"}
    except:
        conn.rollback()
        raise HTTPException(status_code=400, detail="Username already exists")


# LOGIN
@app.post("/login")
def login(data: User):

    cursor.execute(
        "SELECT role, pending_task FROM users WHERE username=%s AND password=%s",
        (data.username, data.password)
    )

    user = cursor.fetchone()

    if user:
        return {
            "UserStatus": 1,
            "UserRole": user[0],
            "UserPendingTask": user[1]
        }

    raise HTTPException(status_code=401, detail="Invalid credentials")
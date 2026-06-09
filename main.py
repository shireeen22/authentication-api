from fastapi import FastAPI
from pydantic import BaseModel
from database import register_user,user_login


app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "Authentication API is Running Successfully 🚀"
    }


class RegisterRequest(BaseModel):
    full_name : str
    email : str
    username: str
    password : str

class LoginRequest(BaseModel):
    username: str
    password:str

#**************Ragister route**********************
@app.post("/register")
def register(request:RegisterRequest):
    success = register_user(
        request.full_name,
        request.email,
        request.username,
        request.password)
    if success:
        return {"success":True,
                "message": "User registered successfully!"}
    else:
        return {"success":False,
                "error": "Username or email already exists"}
    
#*********************Login route***************************

@app.post("/login")
def login(request:LoginRequest):
    user = user_login(
        request.username,
        request.password
    )
    if user:
        return {"success":True,
                "message": "Login successful"}
    else:
        return {
            "success":False,
            "error": "Invalid username or password"
        }

@app.get("/ping")
def ping():
    return {
        "status": "alive"
    }
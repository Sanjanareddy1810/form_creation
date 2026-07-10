from fastapi import FastAPI

app = FastAPI()

# Store users in memory
users = {}

@app.post("/signup")
def signup(user: dict):
    email = user["email"]

    if email in users:
        return {"message": "User already exists"}

    users[email] = user["password"]
    return {"message": "Signup Successful"}

@app.post("/signin")
def signin(user: dict):
    email = user["email"]
    password = user["password"]

    if email in users and users[email] == password:
        return {"message": "Login Successful"}

    return {"message": "Invalid Email or Password"}
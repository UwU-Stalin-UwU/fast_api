from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime, timedelta
import pandas as pd
import uuid
import os
import hashlib

def logging(func):                                               
    def wrapper(*args, **kwargs):
        user_func = func
        orig = func(*args, **kwargs)
        user_func_name = str(user_func.__name__)
        user_name = os.getlogin()
        time_act = str(datetime.now().time())
        day_act =  str(datetime.now().date())
        logs = 'logs.csv'
        if os.path.isfile(logs):                                                                                         
            file_df = pd.read_csv(logs)
            data = {'': [len(file_df)], 'User': [user_name], 'Func': [user_func_name], 'Time':[time_act], 'Date':[day_act]}
            df = pd.DataFrame(data)
            df.to_csv('logs.csv',header=False, index=False, mode='a')
        else:                                                                                                             
            data = {'User': [user_name], 'Func': [user_func_name], 'Time':[time_act], 'Date':[day_act]}
            df = pd.DataFrame(data)
            df.to_csv('logs.csv')
        return orig
    return wrapper

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/assets", StaticFiles(directory="assets"), name="assets")
templates = Jinja2Templates(directory="templates")
USERS = "users.csv"
SESSION_TTL = timedelta(10)
sessions = {}
white_urls = ["/", "/login", "/logout"]

@logging
@app.middleware("http")
async def check_session(request: Request, call_next):
    if request.url.path.startswith("/static") or request.url.path in white_urls:
        return await call_next(request)
    
    session_id = request.cookies.get("session_id")
    if session_id not in sessions:
        return RedirectResponse(url="/")
    
    created_session = sessions[session_id]
    if datetime.now() - created_session > SESSION_TTL:
        del sessions[session_id]
        return RedirectResponse(url="/")
    
    return await call_next(request)

@logging
@app.get("/", response_class=HTMLResponse)
@app.get("/login", response_class=HTMLResponse)
def get_login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@logging
@app.get("/main/admin", response_class=HTMLResponse)
def get_main_page(request: Request):
    return templates.TemplateResponse("whirl.html", {"request": request})

@logging
@app.post("/login")
def login(request: Request,
          username: str = Form(...),
          password: str = Form(...)):
    users = pd.read_csv(USERS)
    print(username)
    print(password)
    if username in users['user'].values[0]:
        if str(users[users["user"] == username].values[0][1]) == password:
            session_id = str(uuid.uuid4())
            sessions[session_id] = datetime.now()
            response = RedirectResponse(url=f'/main/{username}', status_code=302)
            response.set_cookie(key="session_id", value=session_id)
            return response
    return templates.TemplateResponse("login.html",
                                      {"request": request,
                                        "error": "Неверный логин или пароль"})

@logging
@app.get("/logout", response_class=HTMLResponse)
def logout(request: Request):
    try:
        session_id = request.cookies.get("session_id")
        print(session_id)
        del sessions[session_id]
        return templates.TemplateResponse("login.html",
                                        {"request": request,
                                            "message": "Сессия завершена",
                                            "url": "/login"})
    except:
        return RedirectResponse(url="/")

@logging
@app.get("/home/admin", response_class=HTMLResponse)
def get_start_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})
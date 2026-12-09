
# from fastapi import FastAPI

# app = FastAPI()

# #Home route
# @app.get("/")
# def home():
#     return {"message": "FastAPI is working perfectly"}

# #About route
# @app.get("/about")
# def about():
#     return{"message":"It is a about page"}

# #user route
# @app.get("/users")
# def about():
#     return{"User":["Sumit","Mohit","Ritik"],
#         "message":"It is a Uasrs page"}
    

    
# #path parameter
# #room
# @app.get("/room/{room_no}")
# def get_room_no(room_no:int): # (use int and str also)
#     return {"room_no":room_no}

# #Query Parameters
# @app.get("/person")
# def get_person_name(name):
#     return{"Name":name}

# @app.get("/human")
# def get_human_name(h_name:str=None):#None hel to show that it is not a error 
#     return{"Name":h_name}

# @app.get("/product")
# def get_human_name(p_name:int=10):# provide a limit 
#     return{"product_Number":p_name}

# @app.get("/items")
# def get_itmes(name:str=None,price:int=0): # multi paramerer along this(use & operator for combinig)
#     return{"name ot items":name,
#            "price of items":price}





#P0ST API
# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class User(BaseModel):
#     name:str
#     age:int
# #P0ST API

# @app.post("/create_user")
# def create_user(name:str,age:int):
#     return{
#         "name":name,
#         "age":age
        
#     }
    
# @app.post("/user_info")
# def create_user(user:dict): # it contain validaton problem so use pydantic
#     return{
#         "message":"User is created",
#         "Data":user
        
#     }
    
    
# @app.post("/user_information")
# def create_user(user:User): # it contain validaton problem so use pydantic
#     return{
#         "message":"User is created",
#         "Data":user
        
#     }
    
    
    
#PYADANTIC MODEL IN DETAIL
# class Sumit(BaseModel):
#     name:str
#     age:int
#     email:str
    
# @app.post("/info")
# def user_information(data:Sumit):
#     return{"message":"user is created now",
#            "Data":data}

# class Address(BaseModel): # nested parameter
#     city:str
#     pincode:int
# class User(BaseModel):
#     name:str
#     age:int
#     address:Address
    
# @app.post("/my_info")
# def my_info(value:User):
#     return{
#         "message":"All things are given",
#         "info":value
#     }    
    
# @app.post("/my_info1")
# def my_info(value:Address):
#     return{
#         "message":"All things are given",
#         "info":value
#     } 




# #project(TOD0)
# from fastapi import FastAPI
# from pydantic import BaseModel

# app=FastAPI()

# todos=[]
# class Todo(BaseModel):
#     id:int
#     title:str
#     completed:bool
    
# #Create api(post)
# @app.post("/todos")
# def create_todo(todo:Todo):
#     todos.append(todo)
#     return{
#         "message":"Todo added",
#         "data":todo
#     }
 
#  #Read api   
# @app.get("/todo")
# def get_todo():
#     return{
#         "message":"All are in the todos list",
#         "data":todos
#     }
    
# #Read api with path parameter (one only data)
# @app.get("/todo/{todo_id}")
# def get_items(todo_id:int):
#     for todo in todos:
#         if (todo.id==todo_id):
#             return todo
        
#     return{
#         "message":"the value is not find please enter valid number"
#     }
    
# #Update data
# @app.put("/todo/{todo_id}")
# def update_todo(todo_id:int,updated_todo:Todo):
#     for index,todo in enumerate(todos):
#         if todo.id==todo_id:
#             todos[index]=updated_todo
#             return{
#                 "message":"Data Updated",
#                 "data":update_todo
#             }
#     return {"error":"Todo not found"}

# #Delete api
# @app.delete("/todo{todo_id}")
# def delete_todo(todo_id:int):
#     for index,todo in enumerate(todos):
#         if todo.id==todo_id:
#             todos.pop(index)
#             return {
#                 "message":"Delete successfully"
#             }
#     return {"error":"Todo not found"}


# #path+Query+body
# from fastapi import FastAPI
# from pydantic import BaseModel

# app=FastAPI()

# #PUT (user/101?notify=true)
# # {
# #     "name":"Sumit",                the hole thing is call body
# #     "age":24
# # }

# users=[]
# class User(BaseModel):
#     name:str
#     age:int
    
# @app.post("/users")
# def create_user(user:User):
#     users.append(user)
#     return{
#         "message":"User Created",
#         "data":user
#     }

# @app.put("/users/{user_id}")
# def updated_user(user_id:int,user:User,notify:bool=False):
#     if user_id < len(users):
#         users[user_id]=user
#         return{
#             "message":"User Updated",
#             "notify":notify,
#             "data":user
#         }
#     return {
#         "error":"User not found"
#     }
    
# @app.get("/users")
# def get_user():
#     return{
#         "data":users
#     }


#Response model
# from fastapi import FastAPI
# from pydantic import BaseModel

# app=FastAPI()

# # {
# #     "name":"Sumit", not send password to to the user or client
# #     "age":23,                   only send name and age 
# #     "password":12345                     hide password
# # }

# class User (BaseModel):
#     name:str
#     age:int
#     password:str
    
    
# class UserResponse(BaseModel):
#     name:str
#     age:int
    
# @app.get("/user",response_model=UserResponse)
# def get_user():
#     return{
#         "name":"Sumit",
#         "age":23,
#         "password":12345
#     }
    
    
    
#status code & Response
# from fastapi import FastAPI,status,HTTPException
# from pydantic import BaseModel

# app=FastAPI()

# @app.post("/create_user", status_code=status.HTTP_201_CREATED)
# def create_user():
#     return{
#         "message":"user created"
#     }

# #custom response
# @app.get("/user")
# def get_user():
#     return{
#         "status":"Success",
#         "message":"User Featched",
#         "data":{
#             "name":"Sumit",
#             "age":25
#         }
#     }
# #Error handling

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id!=1:
#         raise HTTPException(
#             status_code=404,
#             detail="User Not Found"
#         )
#     return{
#         "id":1,
#         "name":"Sumit"
#     }


    
# from fastapi import FastAPI,status,HTTPException,Request
# from fastapi.responses import JSONResponse
# from pydantic import BaseModel

# app=FastAPI()

#Exceptinon handling

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id !=1:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )
#     return {
#         "id":user_id,
#         "name":"Sumit"
#     }
    
# #Costom Exception Handling
# class UserNotFoundException(Exception):
#     def __init__(self, name:str):
#         self.name=name

# @app.get("/user/{name}")
# def get_name(name:str):
#     if name!="Sumit":
#         raise UserNotFoundException(name)
#     return{
#         "name":name
#     }
    
#Advance handling(custom+globle)
# @app.exception_handler(UserNotFoundException)
# def user_not_found_handler(request:Request,exc:UserNotFoundException):
#     return JSONResponse(
#         status_code=404,
#         content={
#             "status":"error",
#             "message":f"User {exc.name} not Found"
#         }
#     )
                                                        #    problem in this code 
# @app.get("/users/{name}")
# def get_name(name:str):
#     if name!="Sumit":
#         raise UserNotFoundException(name)
#     return{
#         "name":name
#     }


# from fastapi import FastAPI,status,HTTPException,Request,Depends,Header
# from fastapi.responses import JSONResponse
# from pydantic import BaseModel

# app=FastAPI()

#Dependency injection

# def common_logic():
#     return{
#         "message":"Common logic executed"
            
#     }
# @app.get("/home")
# def home(data=Depends(common_logic)):
#     return data

# #Reusable Dependency
# def get_current_user():
#     return{
#         "name":"lauda",
#         "age":30
#     }
    
# @app.get("/my_name")
# def my_name(data= Depends(get_current_user)):
#     return data

# @app.get("/dasboard")
# def my_name(data= Depends(get_current_user)):
#     return data

#Header
# def varify_token(token:str=Header(None)):
#     if token !="mytoken":
#         raise HTTPException(
#             status_code=401,
#             detail="Unauthorized"
#         )
#     return{
#         "user":"Authorize User"
#     }
    
# @app.get("/secure_data")
# def secure_data(user=Depends(varify_token)):
#     return {
#         "message":"Secure data access",
#         "user":user
#     }

# #Middleware
# from fastapi import FastAPI,Request
# import time

# app=FastAPI()

# @app.middleware('http')
# async def my_middleware(request:Request,call_next):
#     print("Request Received")
    
#     response= await call_next(request)
    
#     print("Response Sent")
#     return response

# #logging middleware
# @ app.middleware("http")
# async def log_middleware(request:Request,call_next):
#     start_time=time.time()
    
#     response=await call_next(request)
    
#     process_time=time.time()-start_time
    
#     print(f"Path:{request.url.path}|Time:{process_time}")
    
#     return response


#Database integration
#SQLite
# from fastapi import FastAPI

# app=FastAPI()

# import sqlite3
# conn=sqlite3.connect("test.db",check_same_thread=False)
# cursor=conn.cursor()
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS todos(
#                    id INTEGER PRIMARY KEY,
#                    title TEXT,
#                    completed TEXT
#                    )
                   
# """) 
# conn.commit()

# @app.get("/")
# def home():
#     return{
#         "message":"SQLite Connected successfully"
#     }

#SQLAlchemy

# from sqlalchemy import create_engine,Column,Integer,String
# from sqlalchemy.orm import sessionmaker,declarative_base,Session
# from fastapi import FastAPI,Depends,HTTPException

# app=FastAPI()

# DATABASE_URL="sqlite:///./test.db"

# engine=create_engine(
#     DATABASE_URL,
#     connect_args={"check_same_thread":False}
# )
# sessionLocal=sessionmaker(bind=engine)
# Base=declarative_base()

# class Todo(Base):
#     __tablename__="todos"
#     id=Column(Integer, primary_key=True, index=True)
#     title=Column(String)
#     completed=Column(String)
# Base.metadata.create_all(bind=engine)


# def get_db():
#     db=sessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
        
# # @app.get("/")
# # def home(db:Session=Depends(get_db)):
# #     return{
# #         "message":"DB connected fine"
# #     }


# #CRUD WITH DATABASE
# #CREATE
# @app.post("/todos")
# def create_todos(title:str,db:Session=Depends(get_db)):
#     todo=Todo(title=title,completed="False")
#     db.add(todo)
#     db.commit()
#     db.refresh(todo)
#     return{
#         "message":"Todo Created",
#         "data":todo    
#         }
# # Read data
# @app.get("/todos")
# def get_todos(db:Session=Depends(get_db)):
#     todos=db.query(Todo).all()
#     return {
#         "Total":len(todos),
#         "data":todos
#     }
    
# #one by one read
# @app.get("/todos/{todo_id}")
# def get_data_one_by_one( todo_id=int , db:Session=Depends(get_db)):
#     todo=db.query(Todo).filter(Todo.id==todo_id).first()
    
#     if not todo:
#         raise HTTPException(status_code=404,detail="Todo not found")
#     return todo

# #Update
# @app.put("/todos/{todo_id}")
# def update_data(todo_id:int,title:str,db:Session=Depends(get_db)):
#     todo=db.query(Todo).filter(Todo.id==todo_id).first()
    
#     if not todo:
#         raise HTTPException(status_code=404,detail="Todo not updated")
#     todo.title=title
#     db.commit()
#     return{
#         "message":"Todo Updated",
#         "data":todo
#     }
    
# #Delete
# @app.delete("/todos/{todo_id}")
# def delete_todo(todo_id:int,db:Session=Depends(get_db)):
#     todo=db.query(Todo).filter(Todo.id==todo_id).first()
#     if not todo:
#         raise HTTPException(status_code=404,detail="Todo not updated")
#     db.delete(todo)
#     db.commit()
#     return{
#         "message":"Todo successfully deleted"
#     }
    

#Async Programming
# import time
# import asyncio
# from fastapi import FastAPI

# app=FastAPI()

# @app.get("/")
# async def home():
#     await asyncio.sleep(3)
#     return{
#         "message":"Async Api"
#     }

# def task():
#     time.sleep(3)
#     return "Done"

# async def task():
#     await asyncio.sleep(3)
#     return "Done"


#Authentication Basics
# from fastapi import FastAPI, HTTPException,Depends,Header
# from jose import jwt
# from datetime import datetime,timedelta,timezone

# app=FastAPI()

# SECRET_KEY="myPython"

# ALGORITHM="HS256"

# #Create token
# def create_token(data:dict):
#     to_encode=data.copy()
#     expire=datetime.now(timezone.utc) + timedelta(minutes=30)
#     to_encode.update({
#         "exp":expire
#     })
#     token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
#     return token

# #Login Api(Token Generate)
# @app.post("/Login")
# def login(username:str,password:str):
#     if username !="admin" or password !="1234":
#         raise HTTPException(
#             status_code=401,
#             detail="Invalid Username and passwoard "
#         )
        
#     token=create_token({
#         "sub":username
#     })
#     return{
#         "access_token":token
#     }
    
# #Token Varify
# def varify_token(token:str=Header(None)):
#     try:
#         payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
#     except:
#         raise HTTPException(
#             status_code=401,
#             detail="Invalid or expired token"
#         )


# #protected Route
# @app.get("/secure")
# def secure_data(user=Depends(varify_token)):
#     return{
#         "message":"Secure Data Accessed",
#         "user":user
#     }


#OAuth2+JWT
# from fastapi import FastAPI, HTTPException,Depends
# from jose import jwt,JWTError
# from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
# from datetime import datetime,timedelta,timezone
# from passlib.context import CryptContext

# app=FastAPI()

# SECRET_KEY="myPython"

# ALGORITHM="HS256"

# ACCESS_TOKEN_EXPIRE_MINUTES=30

# #passwoard hassing setup
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# #OauthSetup
# oauth2_schema=OAuth2PasswordBearer(tokenUrl="login")

# #Dummy user  DB
# fake_user_db={
#     "admin":{
#         "username":"admin",
#         "hashed_password":pwd_context.hash("1234")
#     }
# }
# #hash Password
# def hash_password(password:str):
#     return pwd_context.hash(password)

# #verify password
# def verify_passwoard(plain_password,hased_password):
#     return pwd_context.verify(plain_password,hased_password)

# #Create token
# def create_token(data:dict):
#     to_encode=data.copy()
#     expire=datetime.now(timezone.utc) + timedelta(minutes=30)
#     to_encode.update({
#         "exp":expire
#     })
#     token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
#     return token

# #Login Api(OAuth2 Form)
# @app.post("/login")
# def login(form_data:OAuth2PasswordRequestForm=Depends()):
#     user=fake_user_db.get(form_data.username)
#     if not user or not verify_passwoard(form_data.password,user["hashed_password"]):
#         raise HTTPException(
#             status_code=400,
#             detail="Invalid username or password"
#         )
#     access_token=create_token({"sub":form_data.username})
#     return{
#         "access_token":access_token,
#         "token_type":"bearer"
#     }
    
# #Token Varify
# def verify_token(token:str=Depends(oauth2_schema)):
#     try:
#         payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
#         username:str=payload.get("sub")
#         if username is None:
#             raise HTTPException(
#                 status_code=401,
#                 detail="Invalid token"
#             )
#         return username
#     except jwt.JWTError:
#         raise HTTPException(
#             status_code=401,
#             detail="Invalid token"
#         )
        
# #Protected Route
# @app.get("/protected")
# def protected_route(username:str=Depends(verify_token)):
#     return{
#         "message":f"Hello{username},you have access to this protected route",
#         "user":username
#     }


#File Upload and Static File 
# from fastapi import FastAPI,UploadFile,File,HTTPException
# from fastapi.staticfiles import StaticFiles
# import os 
# import shutil

# app=FastAPI()

# #Ensure upload folder exist
# UPLOAD_DIR="uploads"
# if not os.path.exists(UPLOAD_DIR):
#     os.makedirs(UPLOAD_DIR)
    
# #static file setup
# #URL:-HTTp//127.0.0.1.8000/FILES/<FILEnAME
# app.mount("/files",StaticFiles(directory=UPLOAD_DIR),name="files")

# #upload file api
# @app.post("/upload")
# def upload_file(file:UploadFile=File(...)):
#     filename=file.filename
#     file_path=os.path.join(UPLOAD_DIR,filename)
    
#     if not filename:
#         raise HTTPException(status_code=400,detail="File not selected")
#     with open(file_path,"wb") as buffer:
#         shutil.copyfileobj(file.file,buffer)
#         return {
#             "message":"File Uploaded successfully",
#             "fileName":filename,
#             "file_url":f"http://127.0.0.1:8000/files/{filename}"
#         }
        
# #Get file url api
# @app.get("/files/{filename}")
# def get_file(filename:str):
#     file_path=os.path.join(UPLOAD_DIR,filename)
    
#     if not os.path.exists(file_path):
#         raise HTTPException(status_code=404,detail="File not found")
#     return{
#         "file_url":f"http://127.0.0.1:8000/files/{filename}"
#     }

# @app.get("/")
# def home():
#     return{
#         "message":"file Uploaded api Running"
#     }


#CORS Handling(help to connet frontend and backend)
# from  fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# app=FastAPI()

# #Allowed Origins(front-end Url)
# origins=[
#     "http://localhost:5173/"
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins, #allowed frontend
#     allow_credentials=True,
#     allow_methods=["*"],#GET,PUT,POST,DELETE
#     allow_headers=["*"],
# )

# @app.get("/")
# def home():
#     return{
#         "message":"CORS ENABLE API"
#     }



#Environment variable
# from  fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# import os 
# from dotenv import load_dotenv
# from config import settings

# app=FastAPI()

# # load_dotenv()

# #Allowed Origins(front-end Url)
# origins=settings.origins
# # SECRET_KEY=os.getenv("SECRET_KEY")
# # DB_URL=os.getenv("DB_URL")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins, #allowed frontend
#     allow_credentials=True,
#     allow_methods=["*"],#GET,PUT,POST,DELETE
#     allow_headers=["*"],
# )

# @app.get("/")
# def home():
#     return{
#         "message":"CORS ENABLE API"
#     }
# SECRET_KEY="SUMIT"


#Testing Apis
# from fastapi import FastAPI

# app=FastAPI()


# @app.get("/")
# def home():
#     return{
#         "message":"Hello World"
#     }
# @app.get("/add")
# def add(a:int, b:int):
#     return{
#         "result":a+b
#     }


#third party Api integration

# import requests
# response=requests.get("https://jsonplaceholder.typicode.com/posts")  #/1

# data=response.json()
# print(data[:2])

# from fastapi import FastAPI,HTTPException
# import requests

# app=FastAPI()

# #Get all data
# @app.get("/posts")
# def get_posts():
#     url="https://jsonplaceholder.typicode.com/posts"
#     response=requests.get(url)
#     return response.json()

# #take only single data

# @app.get("/posts/{post_id}")
# def get_post(post_id:int):
#     url="https://jsonplaceholder.typicode.com/posts/{post_id}"
#     response=requests.get(url)
#     if response.status_code !=200:
#         raise HTTPException(
#             status_code=404,
#             detail="data not found"
#         )
#     return response.json()

#web crawling
# import requests
# from bs4 import BeautifulSoup

# url="http//:example.com"
# response=requests.get(url)

# soup=BeautifulSoup(requests.text,"html.parse")

# print(soup.title.text)

# from fastapi import FastAPI
# import requests
# from bs4 import BeautifulSoup

# app=FastAPI()

# @app.get("/news")
# def get_news():
#     url="https://indianexpress.com/"
    
#     resposnse=requests.get(url)
#     soup=BeautifulSoup(resposnse.text,"html.parser")
    
#     title=[]
#     for item in soup.find_all("a",class_="article-click topblockNews__sidebarLink"):
#         title.append(item.text)
        
#     return {
#         "news":title[:5]
#     }


#Pagination

# from fastapi import FastAPI
# import requests
# from bs4 import BeautifulSoup

# app=FastAPI()

# @app.get("/news")
# def get_news(page: int=1,limit:int=5):
#     url="https://news.ycombinator.com/"
    
#     resposnse=requests.get(url)
#     soup=BeautifulSoup(resposnse.text,"html.parser")
    
#     title=[]
#     for item in soup.find_all("tr",class_="athing submission"):
#         title.append(item.text)
        
#     #Pagination logic
#     start=(page-1)*limit
#     end=start+limit
#     if(limit>len(title)):
#         return{
#             "message":"Out of limit",
#             "limit":len(title)
#         }       
#     return {
#         "page":page,
#         "limit":limit,
#         "total":len(title),
#         "data":title[start:end]
#     }

#Cashing
# from fastapi import FastAPI
# import requests
# from bs4 import BeautifulSoup
# import time

# app=FastAPI()

# #Cache Storage
# cache_data=[]
# last_fetch=0

# @app.get("/news")
# def get_news():
#     global cache_data,last_fetch
    
#     start=time.time()
#     if time.time()-last_fetch>60:
#         print("Fatching Fresh Data")
#         url= "https://news.ycombinator.com/"
        
#         response=requests.get(url)
        
#         soup=BeautifulSoup(response.text,"html.parser")
        
#         cache_data = [
#             item.select_one("span.titleline > a").text
#             for item in soup.find_all("tr", class_="athing submission")
#             if item.select_one("span.titleline > a")
#         ]
        
#         last_fetch=time.time()
#     else:
#         print("Using catche Data")
        
#     end=time.time()
#     time_taken=round(end-start,4)
#     print("Time Taken: ",time_taken)
    
#     return{
#         "time_taken":time_taken,
#         "data":cache_data[:5]
#     }
        
        
#Rate Limiting 
# from fastapi import FastAPI,Request
# from slowapi import Limiter
# from slowapi.util import get_remote_address
# from slowapi.errors import RateLimitExceeded
# from fastapi.responses import JSONResponse

# app=FastAPI()

# #Limiter SETUP
# Limiter=Limiter(key_func=get_remote_address)
# app.state.Limiter=Limiter

# #Error Handle
# @app.exception_handler(RateLimitExceeded)
# def rate_limit_hander(request:Request,exc:RateLimitExceeded):
#     return JSONResponse(
#         status_code=429,
#         content={
#             "detail":"Too many Requests"
#         }
#     )
    
# #Rate limiter api
# @app.get("/data")
# @Limiter.limit("5/minute")
# def get_data(request:Request):
#     return{
#         "message":"Success"
#     }

#Project Development
from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return{
        "message":"it is a get method",
        "data":"data ony"
    }
    
    
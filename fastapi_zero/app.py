from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from fastapi_zero.schemas import (Message, UserDB, UserPublic, 
                                  UserSchema, UserList)

app = FastAPI()

database = []


# @app.get('/', status_code=HTTPStatus.OK, response_class=HTMLResponse)
@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá mundo!'}


@app.get('/batatinha', status_code=HTTPStatus.OK, response_class=HTMLResponse)
def read_batatinha():
    return """<p>olá mundo</p>"""


@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema):
    user_db = UserDB(**user.model_dump(), id=len(database) + 1)
    database.append(user_db)
    return user_db

@app.get('/users/', status_code=HTTPStatus.OK, response_model= UserList)
def read_users():
    return {'users': database}
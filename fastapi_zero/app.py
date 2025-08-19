from fastapi import FastAPI
from http import HTTPStatus
from fastapi_zero.schemas import Message
# from fastapi.responses import HTMLResponse
app = FastAPI()


# @app.get('/', status_code=HTTPStatus.OK, response_class=HTMLResponse)
@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá mundo!'}

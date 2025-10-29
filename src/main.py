from fastapi import FastAPI
""" Mismo nivel """
from .apis import persona_api

app = FastAPI()

app.include_router(persona_api.router)


""" docs en api swagger
 doc es pruebas estaticas """
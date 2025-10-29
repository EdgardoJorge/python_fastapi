from fastapi import APIRouter
""" subir un nivel python """
from ..services import persona_service

router = APIRouter()

@router.get('/personas')
def obtenerPersonas():
    return persona_service.PersonaService.obtenerPersonas()
    
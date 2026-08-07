from fastapi import APIRouter, HTTPException

from api.heroes import HEROES_DB

router = APIRouter(
    prefix="/api/heroes",
    tags=["Heroes"]
)


@router.get("")
def obtener_heroes():
    return HEROES_DB


@router.get("/{nombre}")
def obtener_heroe(nombre: str):

    key = nombre.lower().replace(" ", "_")

    if key not in HEROES_DB:
        raise HTTPException(404, "Héroe no encontrado")

    return HEROES_DB[key]
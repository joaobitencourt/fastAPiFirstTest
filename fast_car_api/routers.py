from fastapi import FastAPI, APIRouter

#configs da rota
router = APIRouter(
    prefix="/api/vi/cars",
    tags=["cars"]
)

@router.get("/")
def list_cars():
    return {
        'cars': [
            {'id': 1, 'name': 'FIAT', 'modelo': 'UNO'},
            {'id': 2, 'name': 'BYD', 'modelo': 'Mini-Dolphie'},
            {'id': 3, 'name': 'AUDI', 'modelo': 'A3'},
        ]
    }


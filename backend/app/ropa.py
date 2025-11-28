from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_ropa():
    return {"message": "Lista de ropa"}

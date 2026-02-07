from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_items():
    return {"version": "v1", "items": []}
    
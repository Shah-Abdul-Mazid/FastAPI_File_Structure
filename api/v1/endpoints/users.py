from fastapi import APIRouter, HTTPException
from schemas.v1.user import UserCreate, UserUpdate, UserResponse
from services.user_service import UserService
from repositories.user_repository import UserRepository

router = APIRouter(prefix="/users", tags=["Users"])

repo = UserRepository()
service = UserService(repo)

@router.get("/", response_model=list[UserResponse])
def get_users():
    return service.list_users()

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    user = service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate):
    return service.create_user(user.name, user.email)

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate):
    updated = service.update_user(user_id, user.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated

@router.delete("/{user_id}", response_model=UserResponse)
def delete_user(user_id: int):
    deleted = service.delete_user(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return deleted

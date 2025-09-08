from fastapi import APIRouter, Depends, UploadFile, File
from typing import Optional
from models.users import Users
from schemas.users import Admin, UserUpdate, parse_user_update
from utils.security import role_required
from utils.file_upload import upload_file_to_s3
router = APIRouter()

@router.get("/users/")
def get_list_of_user():
    return Users.get_list_of_user()

@router.patch("/users/{id}")
def deactivate_an_account(id: int):
    Users.deactivate(id)

@router.post("/admins/", response_model=int)
def create_an_admin_account(admin: Admin):
    return Users.create_admin_account(admin)

@router.get("/admins/me")
def get_current_account_details(user=Depends(role_required("admin"))):
    return Users.get_account_details(user["id"])

@router.put("/admins/me")
async def update_current_admin_account(
    payload: UserUpdate = Depends(parse_user_update),
    avatar: Optional[UploadFile] = File(None),
    user=Depends(role_required("admin"))
):
    avatar_url = upload_file_to_s3(avatar, "avatars") if avatar else None
    Users.update_account(payload, avatar_url, user["id"])
    return {"message": "Account updated successfully"}

@router.get("/protected")
def protected_route(user=Depends(role_required("admin"))):
    return {"message": f"Hi, you're trying to login as a {user['role']}"}
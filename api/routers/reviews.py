from fastapi import APIRouter, Depends
from schemas.reviews import ReviewCreate
from utils.security import role_required
from models.reviews import Reviews
router = APIRouter()

@router.post("/reviews")
def write_review(review: ReviewCreate, user=Depends(role_required("patient"))):
    Reviews.create_new(review, user["id"])

@router.get("/reviews")
def get_all_reviews(doctor_id: int):
    return Reviews.get_all_reviews_by_doctor_id(doctor_id)


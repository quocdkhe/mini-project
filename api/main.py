from fastapi import FastAPI, File, UploadFile
from utils.file_upload import upload_file_to_s3
from routers import users
from routers import patients
from routers import clinics
from routers import specifications
from routers import doctors
from routers import auth
from routers import schedules
from routers import slots
from routers import appointments
from routers import reviews
from fastapi.middleware.cors import CORSMiddleware

router = FastAPI()

router.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Your Vue app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@router.post("/upload-avatar")
async def upload_avatar(
    file: UploadFile = File(...)
):
    url = upload_file_to_s3(file, folder="avatars")
    
    # Optional: store URL to DB (Peewee or other ORM)
    # User.create(name=name, email=email, avatar_url=url)
    
    return {"url": url}


router.include_router(users.router)
router.include_router(patients.router)
router.include_router(clinics.router)
router.include_router(specifications.router)
router.include_router(doctors.router)
router.include_router(auth.router)
router.include_router(schedules.router)
router.include_router(slots.router)
router.include_router(appointments.router)
router.include_router(reviews.router)


from fastapi import APIRouter
from utils.exception import InvalidCredentialsException
from utils.security import load_user, generate_token
from schemas.users import LoginRequest

router = APIRouter()

@router.post('/login')
def login(payload: LoginRequest):
    user = load_user(email=payload.email, password=payload.password)
    if user:
        token = generate_token(user)
        return {
            'token': token
        }
    else:
        raise InvalidCredentialsException()




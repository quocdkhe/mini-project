# File security.py

from datetime import datetime

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from pydantic import ValidationError
from datetime import datetime, timedelta
from models.users import Users
from utils.helpers import check_password
from utils.exception import UnauthorizedAccessException, TokenExpiredException
from dotenv import load_dotenv
import os

load_dotenv()  # loads from .env file

SECRET_KEY = os.getenv("SECRET_KEY")
SECURITY_ALGORITHM = os.getenv("SECURITY_ALGORITHM")

reusable_oauth2 = HTTPBearer(
    scheme_name='Authorization'
)


def load_user(email, password) -> dict:
    """
        Load user from database, return a dicionary that will be attached to token
    """
    user = Users.select(
        Users.id, Users.name,
        Users.role, Users.avatar, Users.password).where((Users.email == email)).first()
    if user is not None and check_password(password, user.password):
        return {"id": user.id, "name": user.name, "role": user.role, "avatar": user.avatar}
    return None


def generate_token(user) -> str:
    """
        Authenticated => generate a token
    """
    expire = datetime.utcnow() + timedelta(
        seconds=60 * 30  # Expired after 30 minutes
    )
    to_encode = {
        "exp": expire, "user": user
    }
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=SECURITY_ALGORITHM)
    return encoded_jwt


def get_current_user(http_authorization_credentials=Depends(reusable_oauth2)) -> dict:
    """
        Decode the token, check whether token has been expired or not
    """
    try:
        payload = jwt.decode(
            http_authorization_credentials.credentials,
            SECRET_KEY,
            algorithms=[SECURITY_ALGORITHM]
        )
        if datetime.fromtimestamp(payload.get('exp', 0)) < datetime.now():
            raise TokenExpiredException()
        return payload  # return all user info (claims)

    except (jwt.InvalidTokenError):
        raise UnauthorizedAccessException()

def role_required(*required_roles: str):
    def dependency(token: dict = Depends(get_current_user)):
        user_role = token["user"]["role"]
        if required_roles and user_role not in required_roles:
            raise UnauthorizedAccessException()
        return token["user"]
    return dependency



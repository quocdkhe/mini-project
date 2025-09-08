import peewee as p

from models.base import MyBaseModel
from schemas.users import UserSchema, UserUpdate
from schemas.users import Admin
from utils.exception import UserAlreadyExistsException
from utils.helpers import hash_password
from datetime import datetime
from utils.exception import NotFoundException

class Users(MyBaseModel): 
    name = p.CharField(max_length=50, null=False)
    phone = p.CharField(max_length=50, null=False)
    email = p.CharField(max_length=50, null=False)
    role = p.CharField(choices=['doctor', 'patient', 'admin'], max_length=50, null=False)
    password = p.CharField(max_length=255, null=False)
    avatar = p.CharField(max_length=255, null=False)
    is_activated = p.BooleanField(default=True)
    

    @classmethod
    def create_user(cls, user: UserSchema):
        """
            Create a new account, exception when email already exists
        """
        if cls.select().where(cls.email ** user.email.lower()).exists():
            raise UserAlreadyExistsException()
        user.password = hash_password(user.password)
        user_dict = user.dict()
        new_user = cls.create(**user_dict)
        return new_user.id
    
    @classmethod
    def get_list_of_user(cls):
        """
            Get list of user, brief description
        """
        users = cls.select(cls.id, cls.name, cls.role, cls.is_activated)
        return list(users.dicts())
    
    @classmethod
    def deactivate(cls, id: int):
        """
            Deactivate an account
        """
        query = cls.update(is_activated = False).where(cls.id == id)
        rows_updated = query.execute()
        if rows_updated == 0:
            raise NotFoundException()
    
    @classmethod
    def create_admin_account(cls, admin: Admin):
        """
            Create an admin account
        """
        admin.password = hash_password(admin.password)
        admin = cls.create(**admin.dict())
        return admin.id
    
    @classmethod
    def get_account_details(cls, id: int):
        """
            Get account details
        """
        user = cls.select(
            cls.id, cls.name, cls.phone, cls.email, cls.role, cls.avatar
        ).where(cls.id == id).dicts().first()
        if user is None:
            raise NotFoundException()
        return user

    @classmethod
    def update_account(cls, user: UserUpdate, avatar: str, id: int):
        """
            Update account's information
        """
        user_dict = user.dict()
        user_dict["updated_at"] = datetime.now()
        if avatar is not None:
            user_dict["avatar"] = avatar
        query = cls.update(**user_dict).where(cls.id == id)
        rows_updated = query.execute()
        if rows_updated == 0:
            raise NotFoundException()

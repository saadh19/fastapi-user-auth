from fastapi import APIRouter, HTTPException
from database.connection import users_collection
from models.user_model import User, LoginUser
from auth.hash import hash_password, verify_password
from auth.jwt_handler import create_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(user: User):
    if users_collection.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed_pwd = hash_password(user.password)

    user_dict = user.model_dump()
    user_dict["password"] = hashed_pwd

    users_collection.insert_one(user_dict)

    return {"message": "Registered successfully"}


@router.post("/login")
def login(user: LoginUser):
    db_user = users_collection.find_one({"email": user.email})

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=400, detail="Wrong password")

    token = create_token({"email": db_user["email"]})

    return {"access_token": token, "token_type": "bearer"}
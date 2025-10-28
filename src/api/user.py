from fastapi import APIRouter, Depends, HTTPException
from schema.request import SignUpRequest, LoginRequest
from schema.response import UserSchema, JWTResponse
from database.orm import User
from database.repository import UserRepository
from .service import UserService


router = APIRouter(prefix="/users")


@router.post("/sign-up", status_code=201, response_model=UserSchema)
def user_sign_up_handler(
    request: SignUpRequest,
    user_service: UserService = Depends(),
    user_repo: UserRepository = Depends(),
):
    hashed_password: str = user_service.hash_password(
        plain_password=request.password
    )

    user: User = User(username=request.username, password=hashed_password)

    user: User = user_repo.create_user(user=user)
    return user


@router.post("/log-in")
def user_log_in_handler(
    request: LoginRequest,
    user_repo: UserRepository = Depends(),
    user_service: UserService = Depends(),
):
    user: User | None = user_repo.get_user_by_username(username=request.username)

    if not user:
        raise HTTPException(status_code=404, detail="User Not Found")

    verified: bool = user_service.verify_password(
        plain_password=request.password, hashed_password=user.password
    )
    if not verified:
        raise HTTPException(status_code=401, detail="Not Authorized")

    access_token: str = user_service.create_jwt(username=user.username)

    return JWTResponse(access_token=access_token)
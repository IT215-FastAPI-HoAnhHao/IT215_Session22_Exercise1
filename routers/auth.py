from fastapi import APIRouter, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from database import get_db
from exceptions import AppException
from response_utils import build_response
from schemas.user import UserLoginRequest, UserRegisterRequest, UserResponse
from security import decode_access_token
from services import auth_service

router = APIRouter(prefix="/api", tags=["Authentication"])

bearer_scheme = HTTPBearer(auto_error=False)


@router.post("/register")
def register(payload: UserRegisterRequest, request: Request, db: Session = Depends(get_db)):
    try:
        new_user = auth_service.register_user(db, payload)
        return build_response(
            status_code=201,
            message="Đăng ký tài khoản thành công",
            data=UserResponse.model_validate(new_user),
            path=str(request.url.path),
        )
    except AppException as e:
        return build_response(
            status_code=e.status_code,
            message=e.message,
            error=type(e).__name__,
            path=str(request.url.path),
        )


@router.post("/login")
def login(payload: UserLoginRequest, request: Request, db: Session = Depends(get_db)):
    try:
        token, expires_in = auth_service.login_user(db, payload)
        return build_response(
            status_code=200,
            message="Đăng nhập thành công",
            data={
                "access_token": token,
                "token_type": "bearer",
                "expires_in": expires_in,
            },
            path=str(request.url.path),
        )
    except AppException as e:
        return build_response(
            status_code=e.status_code,
            message=e.message,
            error=type(e).__name__,
            path=str(request.url.path),
        )


@router.get("/profile")
def profile(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
):
    try:
        if credentials is None:
            return build_response(
                status_code=401,
                message="Thiếu header Authorization: Bearer <token>",
                error="MissingTokenException",
                path=str(request.url.path),
            )

        payload = decode_access_token(credentials.credentials)
        username = payload["sub"]

        return build_response(
            status_code=200,
            message=f"Welcome, {username}!",
            data={"username": username},
            path=str(request.url.path),
        )
    except AppException as e:
        return build_response(
            status_code=e.status_code,
            message=e.message,
            error=type(e).__name__,
            path=str(request.url.path),
        )

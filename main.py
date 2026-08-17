from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError

from database import init_db
from exceptions import AppException
from response_utils import build_response
from routers import auth

app = FastAPI(
    title="DevConnect - Secure Authentication API",
    description="Phân hệ xác thực an toàn dùng Bcrypt (hash mật khẩu) + JWT (stateless token)",
    version="1.0.0",
)


@app.on_event("startup")
def on_startup():
    init_db()


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return build_response(
        status_code=exc.status_code,
        message=exc.message,
        error=type(exc).__name__,
        path=str(request.url.path),
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return build_response(
        status_code=422,
        message="Dữ liệu đầu vào không hợp lệ",
        error="ValidationError",
        data=exc.errors(),
        path=str(request.url.path),
    )


app.include_router(auth.router)


@app.get("/")
def root():
    return {"message": "DevConnect Authentication API đang chạy. Xem chi tiết tại /docs"}

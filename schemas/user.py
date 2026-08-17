from pydantic import BaseModel, Field, ConfigDict


class UserRegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, examples=["dread22"])
    password: str = Field(..., min_length=6, max_length=100, examples=["MatKhauManh123"])


class UserLoginRequest(BaseModel):
    username: str = Field(..., examples=["dread22"])
    password: str = Field(..., examples=["MatKhauManh123"])


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class ProfileResponse(BaseModel):
    message: str

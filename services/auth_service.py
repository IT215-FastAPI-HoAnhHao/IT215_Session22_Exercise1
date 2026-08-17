from sqlalchemy.orm import Session

from exceptions import InvalidCredentialsException, UsernameAlreadyExistsException
from models.user import User
from schemas.user import UserLoginRequest, UserRegisterRequest
from security import create_access_token, hash_password, verify_password


def register_user(db: Session, payload: UserRegisterRequest) -> User:
    existing_user = db.query(User).filter(User.username == payload.username).first()
    if existing_user:
        raise UsernameAlreadyExistsException(payload.username)

    new_user = User(
        username=payload.username,
        hashed_password=hash_password(payload.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login_user(db: Session, payload: UserLoginRequest) -> tuple[str, int]:
    user = db.query(User).filter(User.username == payload.username).first()

    if not user or not verify_password(payload.password, user.hashed_password):
        raise InvalidCredentialsException()

    token, expires_in = create_access_token(subject=user.username)
    return token, expires_in

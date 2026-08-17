class AppException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class UsernameAlreadyExistsException(AppException):
    def __init__(self, username: str):
        super().__init__(
            message=f"Username '{username}' đã tồn tại, vui lòng chọn username khác",
            status_code=409,
        )


class InvalidCredentialsException(AppException):
    def __init__(self):
        super().__init__(
            message="Invalid username or password",
            status_code=401,
        )


class InvalidTokenException(AppException):
    def __init__(self, message: str = "Token không hợp lệ hoặc đã hết hạn"):
        super().__init__(message=message, status_code=401)

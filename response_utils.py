from datetime import datetime, timezone
from typing import Any, Optional

from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder


def build_response(
    status_code: int,
    message: str,
    data: Optional[Any] = None,
    error: Optional[str] = None,
    path: str = "",
) -> JSONResponse:
    body = {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": jsonable_encoder(data) if data is not None else None,
        "path": path,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    return JSONResponse(status_code=status_code, content=body)

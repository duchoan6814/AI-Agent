from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from app.configs import PERMANENT_BEARER_TOKEN
import logging

logger = logging.getLogger(__name__)


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        """Kiểm tra xem permanent token có hợp lệ không trước khi tiếp tục xử lý request."""
        auth_header = request.headers.get("Authorization")
        if auth_header:
            token_type, token = auth_header.split()
            if token_type.lower() == "bearer" and token == PERMANENT_BEARER_TOKEN:
                return await call_next(request)

        return JSONResponse({"detail": "Unauthorized"}, status_code=401)

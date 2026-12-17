import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from routers import health, upload, metrics
from database import engine
import models

logger = logging.getLogger("rupeeradar")

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="RupeeRadar API")


class CustomExceptionMiddleware(BaseHTTPMiddleware):
    """Global exception middleware preventing unhandled server crashes."""

    async def dispatch(self, request: Request, call_next):
        try:
            return await call_next(request)
        except Exception as exc:
            logger.exception("Unhandled error on %s %s: %s", request.method, request.url.path, exc)
            return JSONResponse(
                status_code=500,
                content={
                    "status": "error",
                    "detail": "An unexpected internal error occurred. Please try again.",
                    "error_type": type(exc).__name__,
                },
            )


app.add_middleware(CustomExceptionMiddleware)

# Configure CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(upload.router)
app.include_router(metrics.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

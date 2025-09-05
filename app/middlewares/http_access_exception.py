# app/middleware/http_logging.py
import logging
import time
import os
import traceback

from fastapi import Request
from fastapi.responses import JSONResponse, Response
from app.logging_config import correlation_id_var

env_name = os.getenv("ENV", "DEV")

"""
Logs latency, method, path
Catches any exceptions down in the pipeline
"""
async def http_access_exception_middleware(request: Request, call_next):
    start_time = time.time()
    correlation_id = request.headers.get("correlationId", "no-correlation-id")
    correlation_id_var.set(correlation_id)

    logger = logging.getLogger("access")

    # Read the request body (and make it available again for downstream)
    try:
        body_bytes = await request.body()
        request_body = body_bytes.decode("utf-8") if body_bytes else ""
        request._receive = lambda: {"type": "http.request", "body": body_bytes}
    except Exception as e:
        request_body = f"Failed to read request body: {e}"

    try:
        response: Response = await call_next(request)
        status_code = response.status_code
    except Exception as exc:
        status_code = 500
        tb_str = traceback.format_exc()
        logger.error("Unhandled exception occurred", exc_info=True)

        response = JSONResponse(
            status_code= status_code,
            content={
                "detail": "Internal Server Error",
                "error": str(exc),
                "trace": tb_str if env_name == "DEV" else "Trace hidden in non-dev environments"
            }
        )

    duration = time.time() - start_time

    # Always log access info — even if it errored
    # just not the health endpoint
    if request.url.path == "/health":
        return response

    logger.info(
        "HTTP Request",
        extra={
            "method": request.method,
            "path": request.url.path,
            "status_code": status_code,
            "latency_ms": round(duration * 1000),
            "correlation_id": correlation_id,
            "request_body": request_body
        }
    )

    return response

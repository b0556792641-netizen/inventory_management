"""נקודת הכניסה של השרת. הפעלה:  uvicorn main:app --reload"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from database.database_setup import create_tables
from routers import (customer_router, inventory_router, io_router, order_router, product_router,
                     report_router)
from utils.exceptions import AppError
from utils.logger import get_logger, setup_logging

setup_logging()
logger = get_logger("main")


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()          # יוצר את הטבלאות אוטומטית בהפעלה
    logger.info("Server started")
    yield
    logger.info("Server stopped")


app = FastAPI(title="Inventory & Order Management System", version="1.0.0", lifespan=lifespan)


@app.exception_handler(AppError)
async def handle_app_error(request: Request, error: AppError) -> JSONResponse:
    """ממיר כל חריגה של המערכת לתשובת JSON עם קוד HTTP מתאים."""
    logger.warning("%s %s -> %s: %s", request.method, request.url.path,
                   type(error).__name__, error.message)
    return JSONResponse(status_code=error.status_code, content={"detail": error.message})


@app.exception_handler(Exception)
async def handle_unexpected_error(request: Request, error: Exception) -> JSONResponse:
    """רשת ביטחון: שגיאה לא צפויה נרשמת ללוג, והשרת לא קורס."""
    logger.exception("Unexpected error on %s %s", request.method, request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


for module in (product_router, customer_router, order_router, inventory_router,
               report_router, io_router):
    app.include_router(module.router)


@app.get("/", tags=["Health"])
def root() -> dict[str, str]:
    return {"message": "Inventory & Order Management API is running", "docs": "/docs"}

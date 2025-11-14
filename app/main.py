# app/main.py
from fastapi import FastAPI
from app.config import settings
from app.routes import auth
from app.middleware import RequestLoggerMiddleware, http_exception_handler
from app.contacts import routes as contacts_routes

app = FastAPI(title=settings.APP_NAME)

# add middleware
app.add_middleware(RequestLoggerMiddleware)

# register exception handler
app.add_exception_handler(Exception, http_exception_handler)

app.include_router(auth.router)
app.include_router(contacts_routes.router)

@app.get("/")
async def root():
    return {"status": "ok", "app": settings.APP_NAME}

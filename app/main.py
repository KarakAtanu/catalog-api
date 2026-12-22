from fastapi import FastAPI
from app.api import register_routers


def create_app():
    app = FastAPI(
        title="Test API",
        description="This is a sample FastAPI application",
        version="1.0.0"
    )
    register_routers(app)
    return app

app = create_app()
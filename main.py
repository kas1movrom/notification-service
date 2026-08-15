from fastapi import FastAPI
from routers import notify, templates, health
import json
from storage import templates_db
import models
from datetime import datetime
from contextlib import asynccontextmanager
from services.cache import cache_service
from routers.exceptions import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        cache_service.client.ping()
        print("Connection is successfull")
    except Exception as e:
        print(f"Error in connection to Redis: {e}")
        raise
    yield


app = FastAPI()
register_exception_handlers(app)
app.include_router(notify.router)
app.include_router(templates.router)
app.include_router(health.router)


def load_templates_from_file():
    try:
        with open("templates.json", "r", encoding="utf-8") as f:
            data = json.load(f)

            for template_id, template_data in data.items():
                template_data["created_at"] = datetime.fromisoformat(
                    template_data["created_at"]
                )
                templates_db[template_id] = models.EmailTemplate(**template_data)
    except FileNotFoundError:
        print("templates.json not found, starting with empty templates")


load_templates_from_file()

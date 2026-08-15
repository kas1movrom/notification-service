# routers/templates.py
import fastapi
import models
import typing
from storage import templates_db
from datetime import datetime
from services.cache import cache_service

router = fastapi.APIRouter(prefix="/templates", tags=["templates"])


@router.get("/", response_model=typing.List[models.EmailTemplate])
def list_templates():
    return list(templates_db.values())


@router.post("/", response_model=models.EmailTemplate)
def create_or_update_template(template: models.EmailTemplate):
    template_id = template.id

    if template_id in templates_db:
        template.updated_at = datetime.now()
    else:
        template.created_at = datetime.now()

    cache_template = cache_service.get(f"{template_id}")
    if cache_template:
        cache_service.delete(f"{template_id}")

    templates_db[template_id] = template
    return template

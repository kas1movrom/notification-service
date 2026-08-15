import fastapi
from datetime import datetime

router = fastapi.APIRouter(prefix="/health", tags=["health"])


@router.get("/")
def health_check():
    return {"status": "ok", "timestamp": datetime.now().isoformat()}

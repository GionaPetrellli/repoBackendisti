from fastapi import APIRouter

router = APIRouter()

@router.get("/web-data")
async def get_frontend_info():
    return {"status": "online", "service": "book-service"}
from fastapi import APIRouter
router = APIRouter()

@router.get("/catalog")
def benefits_catalog():
    return {"plans": [{"id": "basic-health", "name": "Basic Health", "currency": "KES", "premium_monthly": 1200}]}

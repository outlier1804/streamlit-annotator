from fastapi import APIRouter

router = APIRouter()

@router.get("/tasks")
def get_tasks():
    # TODO: Implement task retrieval
    return []

@router.post("/annotations")
def create_annotation():
    # TODO: Implement annotation creation
    return {"status": "success"}

from fastapi import APIRouter
from pydantic import BaseModel
import json, os

router = APIRouter()

class ReflectRequest(BaseModel):
    user_id: str
    pattern_id: int
    reflection_text: str

REFLECT_FILE = "data/reflections.json"

# Ensure file exists
if not os.path.exists(REFLECT_FILE):
    with open(REFLECT_FILE, "w") as f:
        json.dump([], f)

@router.post("/")
def save_reflection(req: ReflectRequest):
    with open(REFLECT_FILE, "r") as f:
        data = json.load(f)
    data.append(req.model_dump())
    with open(REFLECT_FILE, "w") as f:
        json.dump(data, f)
    return {"status": "saved"}

from fastapi import APIRouter, HTTPException, Query
import json, os

router = APIRouter()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data/dsa_patterns.json")

with open(DATA_FILE) as f:
    patterns = json.load(f)

@router.get("/dsa_patterns")
def get_content(pattern_id: int = Query(0, ge=0)):
    if pattern_id >= len(patterns) or pattern_id < 0:
        raise HTTPException(status_code=404, detail="Pattern not found")
    return {"pattern": patterns[pattern_id]}

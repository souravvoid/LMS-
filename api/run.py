from fastapi import APIRouter
from pydantic import BaseModel
import subprocess

router = APIRouter()

class CodeRequest(BaseModel):
    code: str

@router.post("/")
def run_code(req: CodeRequest):
    with open("temp_code.py", "w") as f:
        f.write(req.code)
    try:
        result = subprocess.run(
            ["python", "temp_code.py"],
            capture_output=True, text=True, timeout=5
        )
        return {"output": result.stdout, "error": result.stderr}
    except subprocess.TimeoutExpired:
        return {"output": "", "error": "Code timed out"}

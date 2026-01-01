# backend/services/code_executor.py
import subprocess
import uuid
import os

TEMP_DIR = "temp_codes"
os.makedirs(TEMP_DIR, exist_ok=True)

def run_code(code: str, timeout=5) -> dict:
    """
    Executes the user's Python code safely and returns output and error.
    """
    # Generate a unique filename to avoid conflicts
    filename = os.path.join(TEMP_DIR, f"{uuid.uuid4().hex}.py")
    with open(filename, "w") as f:
        f.write(code)

    try:
        # Run code using subprocess
        result = subprocess.run(
            ["python", filename],
            capture_output=True,
            text=True,
            timeout=timeout
        )
        output = result.stdout
        error = result.stderr
    except subprocess.TimeoutExpired:
        output = ""
        error = "Code execution timed out."
    except Exception as e:
        output = ""
        error = str(e)

    # Clean up temp file
    os.remove(filename)
    return {"output": output, "error": error}

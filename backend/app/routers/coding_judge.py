from fastapi import APIRouter
from pydantic import BaseModel
import subprocess
import tempfile
import os

router = APIRouter(tags=["Coding Judge"])


class CodeRequest(BaseModel):
    code: str


@router.post("/run-code")
def run_code(data: CodeRequest):

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".py",
        mode="w",
        encoding="utf-8"
    )

    temp_file.write(data.code)
    temp_file.close()

    try:

        result = subprocess.run(
            ["python", temp_file.name],
            capture_output=True,
            text=True,
            timeout=5
        )

        return {
            "output": result.stdout,
            "error": result.stderr
        }

    except subprocess.TimeoutExpired:

        return {
            "output": "",
            "error": "Execution Timeout (5 seconds)"
        }

    finally:

        os.remove(temp_file.name)
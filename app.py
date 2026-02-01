from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Line Counter", version="v1")

class Health(BaseModel):
    ok: bool

class LineCountResponse(BaseModel):
    input: str
    line_count: int

@app.get("/health", response_model=Health)
def health():
    return {"ok": True}

@app.get("/v1/line-count", response_model=LineCountResponse)
def line_count(text: str = Query(..., description="Text to count lines for")):
    # Count newline-separated lines. Empty string => 0 lines.
    if text == "":
        count = 0
    else:
        count = len(text.splitlines())
    return {"input": text, "line_count": count}

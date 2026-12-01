from dataclasses import asdict
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from .detection import scan

app = FastAPI(title="AI-DLP Guard development API", version="0.1.0")


@app.exception_handler(RequestValidationError)
async def validation_error(_request: Request, _exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(status_code=422, content={"detail": "Invalid request."})


class ScanRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str = Field(min_length=1, max_length=100_000, strict=True)


class ScanFinding(BaseModel):
    category: Literal["email", "pan", "ifsc", "payment_card"]
    start: int
    end: int
    masked: str
    validation: Literal["format", "luhn"]


class ScanResponse(BaseModel):
    findings: list[ScanFinding]


@app.get("/api/v1/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/scans/text", response_model=ScanResponse)
def scan_text(request: ScanRequest) -> ScanResponse:
    return ScanResponse(findings=[ScanFinding(**asdict(item)) for item in scan(request.text)])

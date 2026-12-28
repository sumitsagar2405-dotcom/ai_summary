import logging
import os

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.database import init_db
from app.routes.contracts import router as contracts_router
from app.routes.analysis import router as analysis_router

logger = logging.getLogger(__name__)


app = FastAPI(
    title="AI vakeel vision",
    description="upload a contract pdf or txt file with help of google gemini api we analyze the pdf and return structured analysis",
    version="1.0.0"
)

_raw_origins = os.getenv("CORS_ORIGINS", "*").strip()
_cors_origins = [o.strip() for o in _raw_origins.split(",") if o.strip()] if _raw_origins else ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error. Please check backend logs."},
    )

app.include_router(contracts_router)
app.include_router(analysis_router)

@app.on_event("startup")
async def startup_event():
    init_db()


@app.get("/")
def root():
    return {
        "app":"vakeel app api",
        "version":"1.0.0",
        "message":{
            "POST contract/upload":"Upload a pdf or txt file and to analyz",
                "GET /contract":"get a list of all uploaded contract",
                "GET /contract/{id}":"Get detail of all contract by id ",
                "POST analysis/analyse/{contract_id}":"Analyse with help of ai and return all the details",
                "GET analysis/{analysis_id}":"Get analysis of a specific contract by ID",
                "GET analysis/contract/{contract_id}":"get a list of all analysis for a specific "
        }
    }






# next video onward we start a to analyze the content with help of AI 
# we integrate ai in this
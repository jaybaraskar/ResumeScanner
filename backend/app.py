
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.resume_routes import router as resume_router
from routes.jd_routes import router as jd_router

from routes.match_routes import router as match_router
from routes.analyze_routes import router as analyze_router


app = FastAPI(title="AI Resume Scanner")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Resume Scanner Backend Running"}


app.include_router(resume_router, prefix="/api")
app.include_router(jd_router, prefix="/api")

app.include_router(match_router, prefix="/api")
app.include_router(analyze_router, prefix="/api")
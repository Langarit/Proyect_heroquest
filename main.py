from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from routers import enemigos, material, heroes, combate

app = FastAPI(
    title="AHQ Conversion Project",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

#app.include_router(enemigos.router)
#app.include_router(material.router)
app.include_router(heroes.router)
#app.include_router(combate.router)


@app.get("/")
async def index():
    return FileResponse(BASE_DIR / "static" / "index.html")
from fastapi import FastAPI
import logging

logger = logging.getLogger(__name__)

# ---- Lifespan handler (correct async generator) ----
async def lifespan(app: FastAPI):
    # Startup
    logger.info("🚀 FastAPI server starting up...")
    # any async startup logic goes here
    yield
    # Shutdown
    logger.info("🛑 FastAPI server shutting down...")

# ---- App Instance ----
app = FastAPI(
    title="FastAPI OOP Blog API",
    version="1.0.0",
    lifespan=lifespan,
)

# ---- Root Route ----
@app.get("/")
def root():
    return {"message": "Server is running successfully!", "status": "ok"}

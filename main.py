from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import router

# 🚀 CREATE APP
app = FastAPI(
    title="AI Data Analyst API",
    description="Backend for AI Data Analyst Dashboard",
    version="1.0"
)

# 🌐 CORS (VERY IMPORTANT for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔗 INCLUDE ROUTES
app.include_router(router)


# 🏠 ROOT API
@app.get("/")
def home():
    return {
        "message": "AI Data Analyst Backend Running 🚀",
        "docs": "https://ai-data-analyst-backend-paiz.onrender.com/docs"
    }


# ❤️ HEALTH CHECK
@app.get("/health")
def health():
    return {
        "status": "ok"
    }
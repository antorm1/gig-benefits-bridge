from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth, earnings, savings, benefits, loans

app = FastAPI(title="Gig Benefits Bridge", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(earnings.router, prefix="/earnings", tags=["earnings"])
app.include_router(savings.router, prefix="/savings", tags=["savings"])
app.include_router(benefits.router, prefix="/benefits", tags=["benefits"])
app.include_router(loans.router, prefix="/loans", tags=["loans"])

@app.get("/health")
def health():
    return {"status":"ok"}

from fastapi import APIRouter

healthRouter = APIRouter()
    
@healthRouter.get("/health")
def health_check():
    return {"status": "healthy"}

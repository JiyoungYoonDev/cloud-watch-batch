from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session
from src.models.metrics import Base
from src.db.database import get_db
from src.crud.metrics import save_metrics, get_recent_metrics
from src.models.metrics import Base, Metrics
from src.db.database import engine
from src.schemas.metrics import MetricsCreate

app = FastAPI()
Base.metadata.create_all(bind=engine)
@app.get('/health')
def health_check():
    return {"status" : "ok"}

@app.post('/metrics')
def create_metrics(data:MetricsCreate, db: Session = Depends(get_db)):
    new_metrics = save_metrics(
        db=db,
        cpu_usage=data.cpu_usage,
        memory_usage=data.memory_usage,
        timestamp=data.timestamp or ""
    )
    return new_metrics

@app.get('/metrics/recent')
def read_metrics(limit: int = 20, db: Session = Depends(get_db)):
    metrics = get_recent_metrics(db, limit=limit)
    return metrics
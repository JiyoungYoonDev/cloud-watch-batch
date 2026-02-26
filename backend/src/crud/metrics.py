from src.models.metrics import Metrics
from sqlalchemy.orm import Session


def save_metrics(db: Session, cpu_usage: float, memory_usage: float, timestamp: str):
    db_metrics = Metrics(
        cpu_usage=cpu_usage,
        memory_usage=memory_usage,
        timestamp=timestamp
    )
    db.add(db_metrics)
    db.commit()
    db.refresh(db_metrics)
    return db_metrics

def get_recent_metrics(db: Session, limit: int=20):
    return db.query(Metrics).order_by(Metrics.id.desc()).limit(limit).all()

from sqlalchemy import Column, Float, Integer, String
from src.db.database import Base

class Metrics(Base):
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True, index=True)
    cpu_usage = Column(Float, nullable=False)
    memory_usage = Column(Float, nullable=False)
    timestamp = Column(String, nullable=False)
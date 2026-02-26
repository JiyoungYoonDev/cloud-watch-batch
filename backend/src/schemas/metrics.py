from typing import Optional

from pydantic import BaseModel


class MetricsCreate(BaseModel):
	cpu_usage: float
	memory_usage: float
	timestamp: Optional[str] = None

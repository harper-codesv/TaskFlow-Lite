from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional


@dataclass
class StepRecord:
    name: str
    started_at: datetime
    finished_at: Optional[datetime] = None
    output: Any = None
    error: Optional[BaseException] = None


@dataclass
class FlowRun:
    name: str
    created_at: datetime
    steps: List[StepRecord] = field(default_factory=list)

    @property
    def success(self) -> bool:
        return all(step.error is None for step in self.steps)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "created_at": self.created_at.isoformat(),
            "steps": [
                {
                    "name": s.name,
                    "started_at": s.started_at.isoformat(),
                    "finished_at": s.finished_at.isoformat()
                    if s.finished_at is not None
                    else None,
                    "error": str(s.error) if s.error is not None else None,
                }
                for s in self.steps
            ],
        }


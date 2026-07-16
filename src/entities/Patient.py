from dataclasses import dataclass, field
from datetime import datetime, timezone
import uuid


def _now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class Patient:
    name: str
    condition: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    assigned_doctor_id: str | None = None
    assigned_room_id: str | None = None
    admitted_at: datetime | None = None

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Patient name cannot be empty")
        if not self.condition or not self.condition.strip():
            raise ValueError("Patient condition cannot be empty")
        self.name = self.name.strip()
        self.condition = self.condition.strip()

    def admit(self, doctor_id: str, room_id: str) -> None:
        self.assigned_doctor_id = doctor_id
        self.assigned_room_id = room_id
        self.admitted_at = _now()

    def transfer(self, new_room_id: str) -> None:
        if not self.assigned_room_id:
            raise ValueError("Patient is not currently admitted to any room")
        self.assigned_room_id = new_room_id

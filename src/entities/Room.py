from dataclasses import dataclass, field
from typing import List
import uuid


@dataclass
class Room:
    room_number: str
    capacity: int
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    patient_ids: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.room_number or not self.room_number.strip():
            raise ValueError("Room number cannot be empty")
        if self.capacity <= 0:
            raise ValueError("Room capacity must be at least 1")
        self.room_number = self.room_number.strip()

    def is_full(self) -> bool:
        return len(self.patient_ids) >= self.capacity

    def add_patient(self, patient_id: str) -> None:
        if self.is_full():
            raise ValueError(f"Room '{self.room_number}' is already full")
        if patient_id in self.patient_ids:
            return  # Patient already in this room
        self.patient_ids.append(patient_id)

    def remove_patient(self, patient_id: str) -> None:
        if patient_id in self.patient_ids:
            self.patient_ids.remove(patient_id)

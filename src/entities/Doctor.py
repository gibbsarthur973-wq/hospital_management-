from dataclasses import dataclass, field
from typing import List
import uuid


@dataclass
class Doctor:
    name: str
    specialization: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    patient_ids: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Doctor name cannot be empty")
        if not self.specialization or not self.specialization.strip():
            raise ValueError("Doctor specialization cannot be empty")
        self.name = self.name.strip()
        self.specialization = self.specialization.strip()

    def assign_patient(self, patient_id: str) -> None:
        if patient_id not in self.patient_ids:
            self.patient_ids.append(patient_id)

    def remove_patient(self, patient_id: str) -> None:
        if patient_id in self.patient_ids:
            self.patient_ids.remove(patient_id)

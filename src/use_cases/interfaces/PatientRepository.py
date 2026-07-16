from abc import ABC, abstractmethod
from typing import List, Optional
from src.entities.Patient import Patient


class PatientRepository(ABC):
    @abstractmethod
    def save_patient(self, patient: Patient) -> Patient:
        """Persist a patient entity."""
        pass

    @abstractmethod
    def find_patient_by_id(self, patient_id: str) -> Optional[Patient]:
        """Find a patient by id."""
        pass

    @abstractmethod
    def find_all_patients(self) -> List[Patient]:
        """Retrieve all patients."""
        pass

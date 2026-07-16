from abc import ABC, abstractmethod
from typing import List, Optional
from src.entities.Doctor import Doctor


class DoctorRepository(ABC):
    @abstractmethod
    def save_doctor(self, doctor: Doctor) -> Doctor:
        """Persist a doctor entity."""
        pass

    @abstractmethod
    def find_doctor_by_id(self, doctor_id: str) -> Optional[Doctor]:
        """Find a doctor by id."""
        pass

    @abstractmethod
    def find_all_doctors(self) -> List[Doctor]:
        """Retrieve all doctors."""
        pass

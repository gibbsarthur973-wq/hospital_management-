import copy
from typing import Dict, List, Optional

from src.entities.Patient import Patient
from src.entities.Room import Room
from src.entities.Doctor import Doctor
from src.use_cases.interfaces.PatientRepository import PatientRepository
from src.use_cases.interfaces.RoomRepository import RoomRepository
from src.use_cases.interfaces.DoctorRepository import DoctorRepository


class InMemoryPatientRepository(PatientRepository, RoomRepository, DoctorRepository):
    """
    In-memory concrete repository adapter for Patients, Rooms, and Doctors.
    """

    def __init__(self) -> None:
        self._patients: Dict[str, Patient] = {}
        self._rooms: Dict[str, Room] = {}
        self._doctors: Dict[str, Doctor] = {}

    # PatientRepository interface implementation
    def save_patient(self, patient: Patient) -> Patient:
        self._patients[patient.id] = copy.deepcopy(patient)
        return copy.deepcopy(self._patients[patient.id])

    def find_patient_by_id(self, patient_id: str) -> Optional[Patient]:
        patient = self._patients.get(patient_id)
        return copy.deepcopy(patient) if patient else None

    def find_all_patients(self) -> List[Patient]:
        return [copy.deepcopy(p) for p in self._patients.values()]

    # RoomRepository interface implementation
    def save_room(self, room: Room) -> Room:
        self._rooms[room.id] = copy.deepcopy(room)
        return copy.deepcopy(self._rooms[room.id])

    def find_room_by_id(self, room_id: str) -> Optional[Room]:
        room = self._rooms.get(room_id)
        return copy.deepcopy(room) if room else None

    def find_all_rooms(self) -> List[Room]:
        return [copy.deepcopy(r) for r in self._rooms.values()]

    # DoctorRepository interface implementation
    def save_doctor(self, doctor: Doctor) -> Doctor:
        self._doctors[doctor.id] = copy.deepcopy(doctor)
        return copy.deepcopy(self._doctors[doctor.id])

    def find_doctor_by_id(self, doctor_id: str) -> Optional[Doctor]:
        doctor = self._doctors.get(doctor_id)
        return copy.deepcopy(doctor) if doctor else None

    def find_all_doctors(self) -> List[Doctor]:
        return [copy.deepcopy(d) for d in self._doctors.values()]

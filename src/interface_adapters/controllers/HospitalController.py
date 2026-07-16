from typing import Any, Dict, List
from src.entities.Patient import Patient
from src.entities.Room import Room
from src.entities.Doctor import Doctor
from src.use_cases.interfaces.PatientRepository import PatientRepository
from src.use_cases.interfaces.RoomRepository import RoomRepository
from src.use_cases.interfaces.DoctorRepository import DoctorRepository
from src.use_cases.AdmitPatient import AdmitPatientInput, AdmitPatientUseCase
from src.use_cases.TransferPatient import TransferPatientInput, TransferPatientUseCase


class HospitalController:
    """
    Controller that translates dictionary inputs into Use Case DTOs
    and formats Use Case outputs into raw dictionary responses.
    """

    def __init__(
        self,
        patient_repo: PatientRepository,
        room_repo: RoomRepository,
        doctor_repo: DoctorRepository
    ) -> None:
        self.patient_repo = patient_repo
        self.room_repo = room_repo
        self.doctor_repo = doctor_repo

        self.admit_use_case = AdmitPatientUseCase(patient_repo, room_repo, doctor_repo)
        self.transfer_use_case = TransferPatientUseCase(patient_repo, room_repo)

    def admit_patient(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Admit a new patient.
        Expected keys in data: 'patient_name', 'condition', 'doctor_id', 'room_id'
        """
        patient_name = data.get("patient_name", "")
        condition = data.get("condition", "")
        doctor_id = data.get("doctor_id", "")
        room_id = data.get("room_id", "")

        input_dto = AdmitPatientInput(
            patient_name=patient_name,
            condition=condition,
            doctor_id=doctor_id,
            room_id=room_id,
        )

        output = self.admit_use_case.execute(input_dto)

        if not output.success:
            return {"success": False, "error": output.message}

        assert output.patient is not None
        return {
            "success": True,
            "message": output.message,
            "patient": self._patient_to_dict(output.patient),
        }

    def transfer_patient(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Transfer an existing patient to a new room.
        Expected keys in data: 'patient_id', 'new_room_id'
        """
        patient_id = data.get("patient_id", "")
        new_room_id = data.get("new_room_id", "")

        input_dto = TransferPatientInput(
            patient_id=patient_id,
            new_room_id=new_room_id,
        )

        output = self.transfer_use_case.execute(input_dto)

        if not output.success:
            return {"success": False, "error": output.message}

        assert output.patient is not None
        return {
            "success": True,
            "message": output.message,
            "patient": self._patient_to_dict(output.patient),
        }

    def get_all_patients(self) -> List[Dict[str, Any]]:
        """Return serialized list of all patients."""
        return [self._patient_to_dict(p) for p in self.patient_repo.find_all_patients()]

    def get_all_rooms(self) -> List[Dict[str, Any]]:
        """Return serialized list of all rooms."""
        return [self._room_to_dict(r) for r in self.room_repo.find_all_rooms()]

    def get_all_doctors(self) -> List[Dict[str, Any]]:
        """Return serialized list of all doctors."""
        return [self._doctor_to_dict(d) for d in self.doctor_repo.find_all_doctors()]

    # -------------------------------------------------------------------------
    # Helper serializers (Presenter logic)
    # -------------------------------------------------------------------------

    def _patient_to_dict(self, patient: Patient) -> Dict[str, Any]:
        return {
            "id": patient.id,
            "name": patient.name,
            "condition": patient.condition,
            "assigned_doctor_id": patient.assigned_doctor_id,
            "assigned_room_id": patient.assigned_room_id,
            "admitted_at": patient.admitted_at.isoformat() if patient.admitted_at else None,
        }

    def _room_to_dict(self, room: Room) -> Dict[str, Any]:
        return {
            "id": room.id,
            "room_number": room.room_number,
            "capacity": room.capacity,
            "patient_ids": room.patient_ids,
        }

    def _doctor_to_dict(self, doctor: Doctor) -> Dict[str, Any]:
        return {
            "id": doctor.id,
            "name": doctor.name,
            "specialization": doctor.specialization,
            "patient_ids": doctor.patient_ids,
        }

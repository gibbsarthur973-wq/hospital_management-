from dataclasses import dataclass

from src.entities.Patient import Patient
from src.entities.Room import Room
from src.use_cases.interfaces.PatientRepository import PatientRepository
from src.use_cases.interfaces.RoomRepository import RoomRepository


@dataclass
class TransferPatientInput:
    patient_id: str
    new_room_id: str


@dataclass
class TransferPatientOutput:
    patient: Patient | None
    success: bool
    message: str


class TransferPatientUseCase:
    def __init__(
        self,
        patient_repo: PatientRepository,
        room_repo: RoomRepository
    ) -> None:
        self.patient_repo = patient_repo
        self.room_repo = room_repo

    def execute(self, input_data: TransferPatientInput) -> TransferPatientOutput:
        # Check if patient exists
        patient = self.patient_repo.find_patient_by_id(input_data.patient_id)
        if not patient:
            return TransferPatientOutput(
                patient=None,
                success=False,
                message=f"Patient '{input_data.patient_id}' not found",
            )

        # Check if patient is currently admitted to a room
        if not patient.assigned_room_id:
            return TransferPatientOutput(
                patient=patient,
                success=False,
                message=f"Patient '{patient.name}' is not currently admitted to any room",
            )

        # Check if new room exists
        new_room = self.room_repo.find_room_by_id(input_data.new_room_id)
        if not new_room:
            return TransferPatientOutput(
                patient=patient,
                success=False,
                message=f"New room '{input_data.new_room_id}' not found",
            )

        # If it is the same room, we can return success immediately
        if patient.assigned_room_id == new_room.id:
            return TransferPatientOutput(
                patient=patient,
                success=True,
                message=f"Patient '{patient.name}' is already in Room '{new_room.room_number}'.",
            )

        # Check if new room is full
        if new_room.is_full():
            return TransferPatientOutput(
                patient=patient,
                success=False,
                message=f"Room '{new_room.room_number}' is already full",
            )

        # Retrieve and update old room
        old_room_id = patient.assigned_room_id
        old_room = self.room_repo.find_room_by_id(old_room_id)
        if old_room:
            old_room.remove_patient(patient.id)
            self.room_repo.save_room(old_room)

        # Add to new room and transfer patient
        new_room.add_patient(patient.id)
        patient.transfer(new_room.id)

        # Persist updated states
        self.patient_repo.save_patient(patient)
        self.room_repo.save_room(new_room)

        return TransferPatientOutput(
            patient=patient,
            success=True,
            message=f"Patient '{patient.name}' successfully transferred to Room '{new_room.room_number}'.",
        )

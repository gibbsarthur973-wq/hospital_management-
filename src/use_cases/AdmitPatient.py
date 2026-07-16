from dataclasses import dataclass

from src.entities.Patient import Patient
from src.entities.Room import Room
from src.entities.Doctor import Doctor
from src.use_cases.interfaces.PatientRepository import PatientRepository
from src.use_cases.interfaces.RoomRepository import RoomRepository
from src.use_cases.interfaces.DoctorRepository import DoctorRepository


@dataclass
class AdmitPatientInput:
    patient_name: str
    condition: str
    doctor_id: str
    room_id: str


@dataclass
class AdmitPatientOutput:
    patient: Patient | None
    success: bool
    message: str


class AdmitPatientUseCase:
    def __init__(
        self,
        patient_repo: PatientRepository,
        room_repo: RoomRepository,
        doctor_repo: DoctorRepository
    ) -> None:
        self.patient_repo = patient_repo
        self.room_repo = room_repo
        self.doctor_repo = doctor_repo

    def execute(self, input_data: AdmitPatientInput) -> AdmitPatientOutput:
        # Check if room exists
        room = self.room_repo.find_room_by_id(input_data.room_id)
        if not room:
            return AdmitPatientOutput(
                patient=None,
                success=False,
                message=f"Room '{input_data.room_id}' not found",
            )

        # Check if doctor exists
        doctor = self.doctor_repo.find_doctor_by_id(input_data.doctor_id)
        if not doctor:
            return AdmitPatientOutput(
                patient=None,
                success=False,
                message=f"Doctor '{input_data.doctor_id}' not found",
            )

        # Create the Patient entity (triggers business validations like empty name)
        try:
            patient = Patient(name=input_data.patient_name, condition=input_data.condition)
        except ValueError as exc:
            return AdmitPatientOutput(
                patient=None,
                success=False,
                message=str(exc),
            )

        # Delegate business rules: check room capacity and add patient
        try:
            room.add_patient(patient.id)
        except ValueError as exc:
            return AdmitPatientOutput(
                patient=None,
                success=False,
                message=str(exc),
            )

        # Perform domain actions
        doctor.assign_patient(patient.id)
        patient.admit(doctor.id, room.id)

        # Persist updated states
        self.patient_repo.save_patient(patient)
        self.room_repo.save_room(room)
        self.doctor_repo.save_doctor(doctor)

        return AdmitPatientOutput(
            patient=patient,
            success=True,
            message=f"Patient '{patient.name}' successfully admitted to Room '{room.room_number}' under Dr. {doctor.name}.",
        )

import sys
import os

# Fix encoding for Windows console
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Add current directory to PYTHONPATH
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.entities.Patient import Patient
from src.entities.Doctor import Doctor
from src.entities.Room import Room
from src.interface_adapters.repositories.InMemoryPatientRepository import InMemoryPatientRepository
from src.use_cases.AdmitPatient import AdmitPatientUseCase, AdmitPatientInput


class InMemoryDoctorRepository:
    def __init__(self):
        self.doctors = {}

    def save_doctor(self, doctor: Doctor) -> Doctor:
        self.doctors[doctor.id] = doctor
        return doctor

    def find_doctor_by_id(self, doctor_id: str) -> Doctor | None:
        return self.doctors.get(doctor_id)

    def find_all_doctors(self) -> list[Doctor]:
        return list(self.doctors.values())


class InMemoryRoomRepository:
    def __init__(self):
        self.rooms = {}

    def save_room(self, room: Room) -> Room:
        self.rooms[room.id] = room
        return room

    def find_room_by_id(self, room_id: str) -> Room | None:
        return self.rooms.get(room_id)

    def find_all_rooms(self) -> list[Room]:
        return list(self.rooms.values())


def test_admit_patient():
    print("\n" + "="*60)
    print("TEST 1: Admit Patient - Valid Case")
    print("="*60)
    
    # Setup repositories
    patient_repo = InMemoryPatientRepository()
    doctor_repo = InMemoryDoctorRepository()
    room_repo = InMemoryRoomRepository()
    
    # Create test data
    doctor = Doctor(name="Dr. Jean", specialization="Cardiology")
    room = Room(room_number="101", capacity=2)
    
    doctor_repo.save_doctor(doctor)
    room_repo.save_room(room)
    
    # Create use case
    admit_use_case = AdmitPatientUseCase(patient_repo, room_repo, doctor_repo)
    
    # Execute
    input_data = AdmitPatientInput(
        patient_name="Marc Desrosiers",
        condition="Fracture jamb",
        doctor_id=doctor.id,
        room_id=room.id
    )
    
    result = admit_use_case.execute(input_data)
    
    print(f"✓ Success: {result.success}")
    print(f"✓ Message: {result.message}")
    if result.patient:
        print(f"✓ Patient ID: {result.patient.id}")
        print(f"✓ Patient Name: {result.patient.name}")
        print(f"✓ Condition: {result.patient.condition}")
        print(f"✓ Doctor ID: {result.patient.assigned_doctor_id}")
        print(f"✓ Room ID: {result.patient.assigned_room_id}")
    
    assert result.success, "Should admit patient successfully"
    assert result.patient is not None, "Patient should be created"
    print("\n✅ TEST PASSED!\n")


def test_admit_patient_invalid_room():
    print("="*60)
    print("TEST 2: Admit Patient - Invalid Room")
    print("="*60)
    
    # Setup
    patient_repo = InMemoryPatientRepository()
    doctor_repo = InMemoryDoctorRepository()
    room_repo = InMemoryRoomRepository()
    
    doctor = Doctor(name="Dr. Marie", specialization="General Surgery")
    doctor_repo.save_doctor(doctor)
    
    admit_use_case = AdmitPatientUseCase(patient_repo, room_repo, doctor_repo)
    
    # Try to admit with non-existent room
    input_data = AdmitPatientInput(
        patient_name="Jean Pierre",
        condition="Infection",
        doctor_id=doctor.id,
        room_id="INVALID_ROOM"
    )
    
    result = admit_use_case.execute(input_data)
    
    print(f"✗ Success: {result.success}")
    print(f"✗ Message: {result.message}")
    
    assert not result.success, "Should fail with invalid room"
    print("✅ TEST PASSED!\n")


def test_admit_patient_invalid_doctor():
    print("="*60)
    print("TEST 3: Admit Patient - Invalid Doctor")
    print("="*60)
    
    # Setup
    patient_repo = InMemoryPatientRepository()
    doctor_repo = InMemoryDoctorRepository()
    room_repo = InMemoryRoomRepository()
    
    room = Room(room_number="202", capacity=1)
    room_repo.save_room(room)
    
    admit_use_case = AdmitPatientUseCase(patient_repo, room_repo, doctor_repo)
    
    # Try to admit with non-existent doctor
    input_data = AdmitPatientInput(
        patient_name="Sophie",
        condition="Migraine",
        doctor_id="INVALID_DOCTOR",
        room_id=room.id
    )
    
    result = admit_use_case.execute(input_data)
    
    print(f"✗ Success: {result.success}")
    print(f"✗ Message: {result.message}")
    
    assert not result.success, "Should fail with invalid doctor"
    print("✅ TEST PASSED!\n")


def test_patient_entity():
    print("="*60)
    print("TEST 4: Patient Entity Validation")
    print("="*60)
    
    # Valid patient
    patient = Patient(name="Alice", condition="Fever")
    print(f"✓ Patient created: {patient.name}")
    
    # Test admit
    patient.admit("doc123", "room456")
    print(f"✓ Patient admitted to room: {patient.assigned_room_id}")
    print(f"✓ Assigned doctor: {patient.assigned_doctor_id}")
    
    # Test transfer
    patient.transfer("room789")
    print(f"✓ Patient transferred to room: {patient.assigned_room_id}")
    
    # Test invalid name
    try:
        invalid_patient = Patient(name="", condition="Cough")
        assert False, "Should raise ValueError"
    except ValueError as e:
        print(f"✓ Validation caught empty name: {e}")
    
    print("✅ TEST PASSED!\n")


if __name__ == "__main__":
    try:
        test_patient_entity()
        test_admit_patient()
        test_admit_patient_invalid_room()
        test_admit_patient_invalid_doctor()
        
        print("="*60)
        print("🎉 ALL TESTS PASSED! 🎉")
        print("="*60)
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

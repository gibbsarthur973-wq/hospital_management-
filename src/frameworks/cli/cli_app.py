import sys
from typing import Dict, Any

from src.entities.Doctor import Doctor
from src.entities.Room import Room
from src.interface_adapters.controllers.HospitalController import HospitalController
from src.interface_adapters.repositories.InMemoryPatientRepository import InMemoryPatientRepository


class _C:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    GREEN  = "\033[32m"
    YELLOW = "\033[33m"
    CYAN   = "\033[36m"
    RED    = "\033[31m"


def _banner(text: str) -> None:
    print(f"\n{_C.BOLD}{_C.CYAN}{'=' * 50}{_C.RESET}")
    print(f"{_C.BOLD}{_C.CYAN}  {text}{_C.RESET}")
    print(f"{_C.BOLD}{_C.CYAN}{'=' * 50}{_C.RESET}\n")


def _ok(msg: str) -> None:
    print(f"{_C.GREEN}  [OK]  {msg}{_C.RESET}")


def _err(msg: str) -> None:
    print(f"{_C.RED}  [Error]  {msg}{_C.RESET}")


def run_cli() -> None:
    # 1. Wire up repository, seed initial data
    repository = InMemoryPatientRepository()
    
    doc_house = Doctor(name="Gregory House", specialization="Diagnostics")
    doc_grey = Doctor(name="Meredith Grey", specialization="General Surgery")
    repository.save_doctor(doc_house)
    repository.save_doctor(doc_grey)

    room_101 = Room(room_number="101", capacity=2)
    room_102 = Room(room_number="102", capacity=1)
    room_103 = Room(room_number="103", capacity=3)
    repository.save_room(room_101)
    repository.save_room(room_102)
    repository.save_room(room_103)

    controller = HospitalController(
        patient_repo=repository,
        room_repo=repository,
        doctor_repo=repository
    )

    _banner("Hospital Management System CLI")
    print("  Commands: admit | transfer | patients | rooms | doctors | quit\n")

    while True:
        try:
            cmd = input(f"{_C.BOLD}> {_C.RESET}").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            break

        if cmd in ("quit", "exit", "q"):
            print("Bye!")
            break

        elif cmd == "admit":
            print("\n  --- Admit New Patient ---")
            name = input("  Patient Name : ").strip()
            condition = input("  Condition    : ").strip()

            # Display available doctors
            print("\n  Available Doctors:")
            docs = controller.get_all_doctors()
            for d in docs:
                print(f"    - ID: {d['id'][:8]}... | Dr. {d['name']} ({d['specialization']})")
            doctor_id_input = input("  Doctor ID (or prefix) : ").strip()

            # Find matching doctor ID by prefix
            doctor_id = None
            for d in docs:
                if d["id"].startswith(doctor_id_input):
                    doctor_id = d["id"]
                    break

            if not doctor_id:
                _err("Invalid Doctor ID.")
                continue

            # Display available rooms
            print("\n  Available Rooms:")
            rooms = controller.get_all_rooms()
            for r in rooms:
                occ = len(r['patient_ids'])
                cap = r['capacity']
                status = "FULL" if occ >= cap else "AVAILABLE"
                print(f"    - ID: {r['id'][:8]}... | Room #{r['room_number']} (Occupancy: {occ}/{cap} - {status})")
            room_id_input = input("  Room ID (or prefix)   : ").strip()

            # Find matching room ID by prefix
            room_id = None
            for r in rooms:
                if r["id"].startswith(room_id_input):
                    room_id = r["id"]
                    break

            if not room_id:
                _err("Invalid Room ID.")
                continue

            # Execute admission
            result = controller.admit_patient({
                "patient_name": name,
                "condition": condition,
                "doctor_id": doctor_id,
                "room_id": room_id
            })

            if result["success"]:
                _ok(result["message"])
            else:
                _err(result["error"])

        elif cmd == "transfer":
            print("\n  --- Transfer Patient ---")
            patients = controller.get_all_patients()
            if not patients:
                print("  (no patients in the hospital)")
                continue

            print("  Admitted Patients:")
            for p in patients:
                room_num = "None"
                # Lookup room number
                for r in controller.get_all_rooms():
                    if r["id"] == p["assigned_room_id"]:
                        room_num = r["room_number"]
                        break
                print(f"    - ID: {p['id'][:8]}... | {p['name']} (Room: {room_num})")

            patient_id_input = input("\n  Patient ID (or prefix) : ").strip()
            patient_id = None
            for p in patients:
                if p["id"].startswith(patient_id_input):
                    patient_id = p["id"]
                    break

            if not patient_id:
                _err("Invalid Patient ID.")
                continue

            print("\n  Available Rooms:")
            rooms = controller.get_all_rooms()
            for r in rooms:
                occ = len(r['patient_ids'])
                cap = r['capacity']
                status = "FULL" if occ >= cap else "AVAILABLE"
                print(f"    - ID: {r['id'][:8]}... | Room #{r['room_number']} (Occupancy: {occ}/{cap} - {status})")

            room_id_input = input("  New Room ID (or prefix) : ").strip()
            new_room_id = None
            for r in rooms:
                if r["id"].startswith(room_id_input):
                    new_room_id = r["id"]
                    break

            if not new_room_id:
                _err("Invalid Room ID.")
                continue

            # Execute transfer
            result = controller.transfer_patient({
                "patient_id": patient_id,
                "new_room_id": new_room_id
            })

            if result["success"]:
                _ok(result["message"])
            else:
                _err(result["error"])

        elif cmd == "patients":
            patients = controller.get_all_patients()
            if not patients:
                print("  (no patients)")
            else:
                print(f"\n  {'ID':<10}  {'NAME':<15}  {'CONDITION':<15}  {'ROOM':<8}  {'DOCTOR'}")
                print(f"  {'-'*65}")
                for p in patients:
                    room_num = "None"
                    for r in controller.get_all_rooms():
                        if r["id"] == p["assigned_room_id"]:
                            room_num = r["room_number"]
                            break
                    doc_name = "None"
                    for d in controller.get_all_doctors():
                        if d["id"] == p["assigned_doctor_id"]:
                            doc_name = d["name"]
                            break
                    print(
                        f"  {p['id'][:8]:<10}  "
                        f"{p['name']:<15}  "
                        f"{p['condition']:<15}  "
                        f"{room_num:<8}  "
                        f"Dr. {doc_name}"
                    )
            print()

        elif cmd == "rooms":
            rooms = controller.get_all_rooms()
            print(f"\n  {'ID':<10}  {'ROOM NUMBER':<15}  {'CAPACITY':<10}  {'PATIENT COUNT'}")
            print(f"  {'-'*55}")
            for r in rooms:
                print(
                    f"  {r['id'][:8]:<10}  "
                    f"{r['room_number']:<15}  "
                    f"{r['capacity']:<10}  "
                    f"{len(r['patient_ids'])}"
                )
            print()

        elif cmd == "doctors":
            doctors = controller.get_all_doctors()
            print(f"\n  {'ID':<10}  {'DOCTOR NAME':<20}  {'SPECIALIZATION':<20}  {'PATIENT COUNT'}")
            print(f"  {'-'*65}")
            for d in doctors:
                print(
                    f"  {d['id'][:8]:<10}  "
                    f"Dr. {d['name']:<20}  "
                    f"{d['specialization']:<20}  "
                    f"{len(d['patient_ids'])}"
                )
            print()

        else:
            print(f"  Unknown command: '{cmd}'")
            print("  Commands: admit | transfer | patients | rooms | doctors | quit")

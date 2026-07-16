# Hospital Management System 🏥

## Overview
A clean architecture implementation of a hospital management system in Python. The system manages patient admissions, doctor assignments, and room allocations with proper separation of concerns and domain-driven design.

## Architecture

```
src/
├── entities/              # Domain models
│   ├── Doctor.py         # Doctor entity
│   ├── Patient.py        # Patient entity
│   └── Room.py           # Room entity
├── use_cases/            # Business logic
│   ├── AdmitPatient.py   # Patient admission use case
│   ├── TransferPatient.py # Patient transfer use case
│   └── interfaces/       # Repository interfaces
├── interface_adapters/   # Adapters & Controllers
│   ├── controllers/      # HospitalController
│   └── repositories/     # InMemory repository implementation
└── frameworks/           # External frameworks
    └── cli/              # Command-line interface
```

## Features

✅ **Admit Patient** - Assign patient to doctor and room
✅ **Transfer Patient** - Move patient to different room
✅ **Room Management** - Track room capacity and occupancy
✅ **Doctor Assignment** - Manage doctor-patient relationships
✅ **Input Validation** - Full validation of all inputs
✅ **Error Handling** - Comprehensive error messages

## Tech Stack

- **Language:** Python 3.13+
- **Architecture:** Clean Architecture / Hexagonal Architecture
- **Pattern:** Repository Pattern, Use Case Pattern
- **Testing:** Unit Tests with comprehensive coverage

## Running the System

### CLI Mode (Default)
```bash
python main.py
```

### Tests
```bash
python test_hospital.py
```

## Project Structure

```
hospital_management/
├── main.py              # Entry point
├── test_hospital.py     # Unit tests
├── .gitignore           # Git ignore rules
├── .git/                # Git repository
└── src/                 # Source code
```

## Git Status

✅ Repository initialized
✅ All files committed
✅ Ready for deployment

## Author
**Gibbs** (gibbsarthur973@gmail.com)

## Date
2026-07-16

---

**Tests Status:** 🎉 ALL PASSING (4/4)

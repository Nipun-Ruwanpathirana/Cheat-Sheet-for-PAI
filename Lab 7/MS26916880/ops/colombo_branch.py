"""
Colombo branch implementation of the hospital system.
"""
from ops.hospital_system import HospitalSystem
from models.patient import Patient
from utils.errors import PatientNotFoundError
from utils.logger import get_logger

logger = get_logger(__name__)

class ColomboBranch(HospitalSystem):
    """Colombo branch using dicts and lists for internal storage."""
    
    def __init__(self):
        self._patients: dict[str, Patient] = {}  # Dictionary keyed by patient_id
        self._devices: list = []                 # Simple list for devices
        self._alerts_generated: int = 0
        self._patient_counter: int = 0           # Used to generate unique IDs

    def admit_patient(self, patient: Patient) -> str:
        self._patient_counter += 1
        patient_id = f"CB-{self._patient_counter:04d}"
        
        self._patients[patient_id] = patient
        logger.info(f"Patient admitted to Colombo Branch: {patient_id}")
        return patient_id

    def discharge_patient(self, patient_id: str) -> None:
        if patient_id not in self._patients:
            raise PatientNotFoundError(f"Patient {patient_id} not found in Colombo Branch.")
            
        del self._patients[patient_id]
        logger.info(f"Patient discharged from Colombo Branch: {patient_id}")

    def register_device(self, device) -> None:
        self._devices.append(device)
        logger.info(f"Device {device.device_id} registered at Colombo Branch.")

    def record_alert(self) -> None:
        self._alerts_generated += 1

    def generate_report(self) -> dict:
        active_devices = sum(1 for device in self._devices if device.is_online())
        return {
            "branch": "Colombo",
            "total_patients": len(self._patients),
            "active_devices": active_devices,
            "alerts_generated": self._alerts_generated
        }
"""
Kandy branch implementation of the hospital system.
"""
from ops.hospital_system import HospitalSystem
from models.patient import Patient
from utils.errors import PatientNotFoundError
from utils.logger import get_logger

logger = get_logger(__name__)

class KandyBranch(HospitalSystem):
    """Kandy branch using lists of tuples and sets for internal storage."""
    
    def __init__(self):
        self._patients: list[tuple[str, Patient]] = []  # List of tuples
        self._devices: set = set()                      # Set for devices
        self._alerts_generated: int = 0
        self._patient_counter: int = 0

    def admit_patient(self, patient: Patient) -> str:
        self._patient_counter += 1
        patient_id = f"KB-{self._patient_counter:04d}"
        
        self._patients.append((patient_id, patient))
        logger.info(f"Patient admitted to Kandy Branch: {patient_id}")
        return patient_id

    def discharge_patient(self, patient_id: str) -> None:
        # We have to iterate through the list of tuples to find the ID
        for i, (p_id, p_obj) in enumerate(self._patients):
            if p_id == patient_id:
                del self._patients[i]
                logger.info(f"Patient discharged from Kandy Branch: {patient_id}")
                return
                
        # If the loop finishes without returning, the patient wasn't found
        raise PatientNotFoundError(f"Patient {patient_id} not found in Kandy Branch.")

    def register_device(self, device) -> None:
        self._devices.add(device)
        logger.info(f"Device {device.device_id} registered at Kandy Branch.")

    def record_alert(self) -> None:
        self._alerts_generated += 1

    def generate_report(self) -> dict:
        active_devices = sum(1 for device in self._devices if device.is_online())
        return {
            "branch": "Kandy",
            "total_patients": len(self._patients),
            "active_devices": active_devices,
            "alerts_generated": self._alerts_generated
        }
"""
Hospital system contract defining operations for all branches.
"""
from abc import ABC, abstractmethod
from models.patient import Patient

class HospitalSystem(ABC):
    """
    Abstract interface for hospital branch operations.
    """
    
    @abstractmethod
    def admit_patient(self, patient: Patient) -> str:
        """Admits a patient and returns a generated patient_id."""
        pass

    @abstractmethod
    def discharge_patient(self, patient_id: str) -> None:
        """Discharges a patient by their ID."""
        pass

    @abstractmethod
    def register_device(self, device) -> None:
        """Registers a medical device to the branch."""
        pass
        
    @abstractmethod
    def record_alert(self) -> None:
        """Increments the generated alerts counter."""
        pass

    @abstractmethod
    def generate_report(self) -> dict:
        """Returns a summary report of branch operations."""
        pass
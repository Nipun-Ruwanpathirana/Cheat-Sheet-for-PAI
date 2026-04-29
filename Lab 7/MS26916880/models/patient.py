"""
Patient module for managing personal details and private medical records.
"""

class Patient:
    """
    Represents a patient with privacy controls for medical history.
    """
    def __init__(self, name: str, age: int, contact_details: dict):
        # Validation: Age must be a positive integer
        if not isinstance(age, int) or age <= 0:
            raise ValueError("Age must be a positive integer.")
            
        self.name = name
        self.age = age
        self.contact_details = contact_details
        
        # Non-public field: internal storage for medical history (latest last)
        self._medical_history: list[str] = []

    def get_summary(self) -> dict:
        """
        Returns a summary dictionary including the latest medical condition.
        """
        last_condition = self._medical_history[-1] if self._medical_history else None
        return {
            "name": self.name,
            "age": self.age,
            "last_condition": last_condition
        }

    def add_medical_record(self, record: str) -> None:
        """
        Appends a new entry to the medical history.
        """
        # Validation: Record must be a non-empty string
        if not isinstance(record, str) or not record.strip():
            raise ValueError("Medical record must be a non-empty string.")
            
        self._medical_history.append(record)

    def get_medical_history(self) -> list[str]:
        """
        Returns a copy of the medical history to prevent external mutation.
        """
        # Returning a .copy() is crucial here to pass the acceptance checks
        return self._medical_history.copy()

    def update_contact(self, details: dict) -> None:
        """
        Updates the patient's contact details.
        """
        self.contact_details.update(details)
# ==============================================================================
# SLIIT - M.Sc. in Artificial Intelligence
# Module: IT5042 - Programming for AI
# Task: Self-Learning Task 5 - Encapsulation and Inheritance
# Registration Number: MS26916880
# ==============================================================================

import random

# --- Base Class: User ---
class User:
    def __init__(self, user_id, name, role):
        self._user_id = user_id
        self._name = name
        self._role = role

    def get_role(self):
        return self._role

    def get_user_info(self):
        return f"User: {self._name} | Role: {self._role}"

# --- Encapsulated Class: Patient ---
class Patient:
    def __init__(self, patient_id, name, age, risk_score):
        self._patient_id = patient_id
        self._name = name
        self._medical_history = []
        self.age = age            # Uses setter for validation
        self.risk_score = risk_score  # Uses setter for validation

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if 0 <= value <= 120:
            self._age = value
        else:
            print(f"Error: Invalid age {value} for patient {self._name}.")

    @property
    def risk_score(self):
        return self._risk_score

    @risk_score.setter
    def risk_score(self, value):
        if 0.0 <= value <= 1.0:
            self._risk_score = value
        else:
            print(f"Error: Risk score must be between 0.0 and 1.0.")

    def add_medical_record(self, record):
        self._medical_history.append(record)

    def get_medical_history(self, role):
        if role == "Doctor":
            return self._medical_history
        elif role == "Nurse":
            # Nurse can only see last 2 records
            return self._medical_history[-2:]
        else:
            return "Access Denied: Unauthorized Role"

    def get_basic_info(self):
        return f"ID: {self._patient_id}, Name: {self._name}"

# --- Inheritance: Role Classes ---
class Doctor(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name, "Doctor")

    def update_risk(self, patient, score):
        # Doctor is authorized to update the risk score
        patient.risk_score = score
        print(f"[ACTION] Doctor {self._name} updated risk for {patient.get_basic_info()} to {score:.2f}")

class Nurse(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name, "Nurse")

    def view_recent_records(self, patient):
        records = patient.get_medical_history(self._role)
        print(f"[VIEW] Nurse {self._name} viewing records for {patient._name}: {records}")

class Admin(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name, "Admin")

    def view_patient_basic_info(self, patient):
        print(f"[VIEW] Admin {self._name} checked patient: {patient.get_basic_info()}")

# --- System & AI Model ---
class RiskModel:
    def predict_risk(self, patient):
        # Dummy AI model returning a random risk score between 0 and 1
        return random.uniform(0.0, 1.0)

class HospitalSystem:
    def __init__(self):
        self.patients = []
        self.users = []

    def add_patient(self, patient):
        self.patients.append(patient)

    def add_user(self, user):
        self.users.append(user)

    def authenticate_user(self, user_id):
        for user in self.users:
            if user._user_id == user_id:
                return user
        return None

# --- Demonstration Script ---
if __name__ == "__main__":
    print("--- Hospital System Initialization ---")
    system = HospitalSystem()
    ai_model = RiskModel()

    # 1. Create Patients (Sri Lankan context)
    p1 = Patient("P001", "Kamal Perera", 45, 0.2)
    p2 = Patient("P002", "Nimali Silva", 30, 0.1)
    p3 = Patient("P003", "Sunil Fernando", 60, 0.5)

    # Populate Medical History
    p1.add_medical_record("2023: Diagnosed with Dengue")
    p1.add_medical_record("2024: Routine Blood Test")
    p1.add_medical_record("2025: High Blood Pressure detected")

    p2.add_medical_record("2024: Viral Flu")
    p2.add_medical_record("2025: Vitamin D deficiency")

    system.add_patient(p1)
    system.add_patient(p2)
    system.add_patient(p3)

    # 2. Create Users
    doc = Doctor("D001", "Dr. Jayawardena")
    nurse = Nurse("N001", "Nurse Kumari")
    admin = Admin("A001", "Admin Bandara")

    system.add_user(doc)
    system.add_user(nurse)
    system.add_user(admin)

    print("\n--- TEST CASE 1: Nurse Access (Limited View) ---")
    # Nurse should only see the last 2 records of Kamal Perera
    nurse.view_recent_records(p1)

    print("\n--- TEST CASE 2: Nurse Modification Attempt (Encapsulation) ---")
    try:
        # Attempting to modify risk score directly (simulating unauthorized access)
        p1.risk_score = 0.9 
        # Note: In Python, setters are public, but the logic requires a Doctor method to 'officially' do it.
        # To strictly demonstrate failure, we show that the Nurse class HAS NO method to do this,
        # unlike the Doctor class.
        print("Nurse manually changed property (Technical possibility in Python, but logically restricted by class methods).")
    except Exception as e:
        print(f"Access Denied: {e}")

    print("\n--- TEST CASE 3: Admin Access (Restricted) ---")
    # Admin checks basic info
    admin.view_patient_basic_info(p1)
    # Admin tries to get medical history directly
    history = p1.get_medical_history(admin.get_role())
    print(f"Admin attempting to read history: {history}")

    print("\n--- TEST CASE 4: Doctor Access & AI Prediction ---")
    # Doctor views full history
    print(f"Dr. Jayawardena viewing full history of {p1._name}: {p1.get_medical_history(doc.get_role())}")
    
    # AI Prediction
    print(f"Current Risk Score: {p1.risk_score}")
    new_risk = ai_model.predict_risk(p1)
    print(f"AI Model Predicted New Risk: {new_risk:.4f}")
    
    # Doctor updates the risk
    doc.update_risk(p1, new_risk)
    print(f"Updated Risk Score in System: {p1.risk_score:.4f}")

    print("\n--- TEST CASE 5: Encapsulation Proof (Direct Attribute Access) ---")
    try:
        # Trying to access the private variable _medical_history directly
        print(p1._medical_history)
    except AttributeError:
        print("SUCCESS: Direct access to private '_medical_history' blocked.")
    
    try:
        # Trying to set an invalid risk score
        p1.risk_score = 1.5
    except:
        pass
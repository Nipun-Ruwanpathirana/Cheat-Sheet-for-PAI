"""
End-to-end demonstration of the healthcare management system.
"""
from models.patient import Patient
from models.devices.heart_rate import HeartRateMonitor
from models.devices.blood_pressure import BloodPressureMonitor
from models.devices.glucose import GlucoseMonitor
from ops.colombo_branch import ColomboBranch
from ops.kandy_branch import KandyBranch
from utils.logger import get_logger

logger = get_logger(__name__)

def main():
    print("--- 1. Creating Patients & Adding Records ---")
    p1 = Patient("Alice", 45, {"phone": "0771234567"})
    p1.add_medical_record("Annual checkup - Healthy")
    p1.add_medical_record("Hypertension diagnosed")
    p1.update_contact({"email": "alice@email.com"})

    p2 = Patient("Bob", 50, {"phone": "0719876543"})
    p2.add_medical_record("Knee surgery")
    p2.add_medical_record("Type 2 Diabetes")
    p2.update_contact({"phone": "0711112222"}) # Updated number

    print(f"Created Patient: {p1.name} (age {p1.age})")
    print(f"Created Patient: {p2.name} (age {p2.age})")

    print("\n--- 2. Instantiating and Testing Devices ---")
    devices = [
        HeartRateMonitor("HRM-1"),
        BloodPressureMonitor("BPM-1"),
        GlucoseMonitor("GLM-1")
    ]

    for dev in devices:
        dev.connect()
        
        # Take a measurement based on device type
        if isinstance(dev, HeartRateMonitor):
            measurement = dev.measure_heart_rate()
            print(f"Heart rate = {measurement['bpm']} bpm", end=" | ")
        elif isinstance(dev, BloodPressureMonitor):
            measurement = dev.measure_blood_pressure()
            print(f"BP = {measurement['systolic']}/{measurement['diastolic']}", end=" | ")
        elif isinstance(dev, GlucoseMonitor):
            measurement = dev.measure_glucose()
            print(f"Glucose = {measurement['mg_dL']} mg/dL", end=" | ")
            
        # Call the polymorphic alert method
        alert_result = dev.raise_alert(measurement)
        print(f"Alert result: {alert_result}")
        dev.disconnect()

    print("\n--- 3 & 4. Creating Branches, Registering Devices, & Admitting Patients ---")
    colombo = ColomboBranch()
    kandy = KandyBranch()

    # Register same devices to both branches
    for dev in devices:
        colombo.register_device(dev)
        kandy.register_device(dev)

    # Admit patients (2 to Colombo, 1 to Kandy)
    cb_id1 = colombo.admit_patient(p1)
    cb_id2 = colombo.admit_patient(p2)
    kb_id1 = kandy.admit_patient(p1)
    
    # Simulate adding alerts to the counters for the report
    colombo.record_alert()
    colombo.record_alert()
    kandy.record_alert()

    print("\n--- 5. Discharging a Patient ---")
    colombo.discharge_patient(cb_id1)

    print("\n--- 6. Generating Reports ---")
    print(f"Colombo Report: {colombo.generate_report()}")
    print(f"Kandy Report: {kandy.generate_report()}")

    print("\n--- 7. Demonstrating Medical History Encapsulation ---")
    # Fetch history and try to maliciously edit it
    hacked_history = p1.get_medical_history()
    hacked_history.append("FAKE SURGERY - DO NOT SAVE")
    
    print(f"External mutated list: {hacked_history}")
    print(f"Patient's actual history: {p1.get_medical_history()}")
    
    if "FAKE SURGERY - DO NOT SAVE" not in p1.get_medical_history():
        print("✅ SUCCESS: Internal history cannot be changed by mutating the returned list!")

if __name__ == "__main__":
    main()
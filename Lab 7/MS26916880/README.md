# Self-Learning Task 7
# MS26916880

A well-structured Object-Oriented Python application that manages patients, medical devices, and branch operations across a hospital network.

## How to Run `demo.py`
Ensure you have Python 3.9+ installed. Open your terminal, navigate to the root directory (`healthcare/`), and run:
```bash
python demo.py




Module Design

1. Patient Records (models/patient.py)

Design Choice: Strict Encapsulation and Data Validation
The core design philosophy for the Patient class is data privacy. The patient's medical history is stored as a non-public attribute (_medical_history) to prevent direct external access. To satisfy the requirement that external callers cannot mutate the internal store, the get_medical_history() method is designed to return a shallow copy (.copy()) of the list rather than the reference to the list itself. Additionally, strict type and value validation was implemented in the constructor and add_medical_record methods to guarantee data integrity (e.g., ensuring age is a positive integer).

2. Medical Devices (models/devices/)

Design Choice: Inheritance, DRY Principle, and Polymorphism
The device subsystem utilizes an Abstract Base Class (BaseDevice) to establish a strict contract for all medical monitors. To adhere to the DRY (Don't Repeat Yourself) principle, state management logic (connecting/disconnecting and raising errors for invalid transitions) is centralized in a non-public helper method (_transition_status) within the base class. The subclasses (HeartRateMonitor, BloodPressureMonitor, GlucoseMonitor) demonstrate polymorphism: they inherit the base connection logic but uniquely implement their specific measure_* and raise_alert(measurement) methods based on distinct medical thresholds.

3. Hospital Operations (ops/)

Design Choice: Interface Contract and Data Structure Independence
The operations module is designed around a common interface, HospitalSystem, which acts as a contract that all branches must follow. This ensures that the external API (admit_patient, discharge_patient, generate_report) remains perfectly consistent across the system. However, the internal implementations diverge completely to demonstrate structural flexibility: ColomboBranch relies on dictionaries and lists for O(1) lookups by ID, whereas KandyBranch uses lists of tuples and sets. This design guarantees that the broader application can interact with any branch polymorphically without needing to know how its data is stored under the hood.

4. Utilities (utils/)

Design Choice: Centralized Cross-Cutting Concerns
Logging and error handling are extracted into their own utility modules to keep the core business logic clean. logger.py provides a single point of configuration for formatting and stream handling, ensuring uniform log outputs across all modules without redundant setup code. errors.py defines explicit, domain-specific exceptions (like AlreadyOnlineError and PatientNotFoundError). Using custom exceptions makes the error handling far more readable and allows the system to gracefully catch and manage specific edge cases rather than relying on generic Python runtime errors.
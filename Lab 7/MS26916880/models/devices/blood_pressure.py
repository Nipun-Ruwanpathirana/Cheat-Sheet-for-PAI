"""
Blood pressure monitor module.
"""
import random
from models.devices.base_device import BaseDevice
from utils.logger import get_logger

logger = get_logger(__name__)

class BloodPressureMonitor(BaseDevice):
    """Monitor for measuring patient blood pressure."""
    
    def measure_blood_pressure(self) -> dict:
        """Simulates a blood pressure measurement."""
        return {
            "systolic": random.randint(100, 160),
            "diastolic": random.randint(60, 100)
        }

    def raise_alert(self, measurement: dict) -> str:
        """Alerts if systolic >= 140 or diastolic >= 90."""
        systolic = measurement.get("systolic", 0)
        diastolic = measurement.get("diastolic", 0)
        
        msg = "Abnormal blood pressure detected!" if systolic >= 140 or diastolic >= 90 else "OK"
        
        if msg != "OK":
            logger.info(f"Alert on {self.device_id}: {msg}")
            
        return msg
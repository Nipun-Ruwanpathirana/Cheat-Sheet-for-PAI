"""
Heart rate monitor module.
"""
import random
from models.devices.base_device import BaseDevice
from utils.logger import get_logger

logger = get_logger(__name__)

class HeartRateMonitor(BaseDevice):
    """Monitor for measuring patient heart rate."""
    
    def measure_heart_rate(self) -> dict:
        """Simulates a heart rate measurement."""
        return {"bpm": random.randint(60, 150)}

    def raise_alert(self, measurement: dict) -> str:
        """Alerts if heart rate is greater than 120 bpm."""
        bpm = measurement.get("bpm", 0)
        msg = "High heart rate detected!" if bpm > 120 else "OK"
        
        if msg != "OK":
            logger.info(f"Alert on {self.device_id}: {msg}")
            
        return msg
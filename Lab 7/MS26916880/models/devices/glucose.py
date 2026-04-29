"""
Glucose monitor module.
"""
import random
from models.devices.base_device import BaseDevice
from utils.logger import get_logger

logger = get_logger(__name__)

class GlucoseMonitor(BaseDevice):
    """Monitor for measuring patient blood sugar levels."""
    
    def measure_glucose(self) -> dict:
        """Simulates a glucose measurement."""
        return {"mg_dL": random.randint(50, 250)}

    def raise_alert(self, measurement: dict) -> str:
        """Alerts if blood sugar is out of the 70-180 range."""
        mg_dl = measurement.get("mg_dL", 0)
        
        msg = "Blood sugar level out of range!" if mg_dl < 70 or mg_dl > 180 else "OK"
        
        if msg != "OK":
            logger.info(f"Alert on {self.device_id}: {msg}")
            
        return msg
"""
Base device module providing common contract and status management.
"""
from abc import ABC, abstractmethod
from utils.errors import AlreadyOnlineError, AlreadyOfflineError
from utils.logger import get_logger

logger = get_logger(__name__)

class BaseDevice(ABC):
    """
    Abstract base class for all medical devices.
    """
    def __init__(self, device_id: str):
        self.device_id = device_id
        self.status = "offline"

    def _transition_status(self, new_status: str) -> None:
        """
        Internal helper to manage status transitions and keep logic DRY.
        """
        if self.status == new_status:
            if new_status == "online":
                raise AlreadyOnlineError(f"Device {self.device_id} is already online.")
            else:
                raise AlreadyOfflineError(f"Device {self.device_id} is already offline.")
        
        self.status = new_status

    def connect(self) -> None:
        """Connects the device and sets status to online."""
        self._transition_status("online")
        logger.info(f"Device {self.device_id} connected.")

    def disconnect(self) -> None:
        """Disconnects the device and sets status to offline."""
        self._transition_status("offline")
        logger.info(f"Device {self.device_id} disconnected.")

    def is_online(self) -> bool:
        """Returns True if the device is currently online."""
        return self.status == "online"

    @abstractmethod
    def raise_alert(self, measurement: dict) -> str:
        """
        Evaluates a measurement and returns an alert string. 
        Must be implemented by subclasses.
        """
        pass
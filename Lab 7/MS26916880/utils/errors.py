"""
Custom exceptions for the healthcare system.
"""

class AlreadyOnlineError(Exception):
    """Raised when attempting to connect a device that is already online."""
    pass

class AlreadyOfflineError(Exception):
    """Raised when attempting to disconnect a device that is already offline."""
    pass

class PatientNotFoundError(Exception):
    """Raised when a patient cannot be found in the branch records."""
    pass
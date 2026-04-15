"""
Base Validator Class

All validators inherit from this base class.
"""

from typing import Dict, Any
from abc import ABC, abstractmethod


class BaseValidator(ABC):
    """Abstract base class for all validators"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize validator

        Args:
            config: Validator configuration dictionary
        """
        self.config = config
        self.name = config.get('name', self.__class__.__name__)
        self.enabled = config.get('enabled', True)
        self.weight = config.get('weight', 0.1)

    @abstractmethod
    def validate(self, referrer: str, traffic_data: Dict[str, Any], metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate a referrer

        Args:
            referrer: The referrer URL to validate
            traffic_data: Traffic metrics (clicks, users, etc.)
            metadata: Additional metadata about the referrer

        Returns:
            Validation result dictionary with:
                - status: 'PASS' or 'FAIL'
                - reason: Human-readable reason
                - confidence: 0.0 to 1.0 confidence in the result
                - details: Additional details (optional)
        """
        pass

    def is_enabled(self) -> bool:
        """Check if validator is enabled"""
        return self.enabled

    def get_weight(self) -> float:
        """Get validator weight for scoring"""
        return self.weight

    def get_name(self) -> str:
        """Get validator name"""
        return self.name

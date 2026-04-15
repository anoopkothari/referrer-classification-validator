"""
Config Loader Utility

Loads and validates configuration files.
"""

import yaml
from typing import Dict, Any
from pathlib import Path


class ConfigLoader:
    """Utility for loading configuration files"""

    @staticmethod
    def load_yaml(file_path: str) -> Dict[str, Any]:
        """
        Load YAML configuration file

        Args:
            file_path: Path to YAML file

        Returns:
            Configuration dictionary
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Config file not found: {file_path}")

        with open(path, 'r') as f:
            config = yaml.safe_load(f)

        return config or {}

    @staticmethod
    def validate_config(config: Dict[str, Any], required_keys: list) -> bool:
        """
        Validate that config has required keys

        Args:
            config: Configuration dictionary
            required_keys: List of required keys

        Returns:
            True if valid, raises ValueError otherwise
        """
        missing = [key for key in required_keys if key not in config]

        if missing:
            raise ValueError(f"Missing required config keys: {missing}")

        return True

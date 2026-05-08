import yaml
import os
import logging

logger = logging.getLogger(__name__)

class Config:
    def __init__(self, config_path="config.yaml"):
        self.config_path = config_path
        self._config = self._load_config()

    def _load_config(self) -> dict:
        if not os.path.exists(self.config_path):
            logger.warning(f"Config file {self.config_path} not found. Using default settings.")
            return {}

        try:
            with open(self.config_path, "r") as f:
                return yaml.safe_load(f) or {}
        except Exception as e:
            logger.error(f"Error loading config file {self.config_path}: {e}")
            return {}

    def get(self, section: str, key: str, default=None):
        return self._config.get(section, {}).get(key, default)

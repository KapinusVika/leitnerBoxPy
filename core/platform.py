# core/platform.py
import os

from core.driver_factory import load_config

def get_platform():
    config = load_config()
    return os.getenv("PLATFORM", config.get("platform", "android")).lower()

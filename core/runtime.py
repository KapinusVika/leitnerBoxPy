_current_platform = None

def set_platform(platform: str):
    global _current_platform
    _current_platform = platform.lower()

def get_platform():
    if not _current_platform:
        raise RuntimeError("Platform is not initialized. Did you forget to create driver?")
    return _current_platform

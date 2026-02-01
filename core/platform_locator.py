from core.runtime import get_platform


class PlatformLocator:
    def __init__(self, android, ios):
        self.android = android
        self.ios = ios

    def __call__(self):
        platform = get_platform()
        return self.ios if platform == "ios" else self.android


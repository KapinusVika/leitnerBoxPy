import yaml
from appium.webdriver.webdriver import WebDriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
import os
import subprocess
from core.runtime import set_platform

def load_config():
    with open("config/settings.yaml", "r") as f:
        return yaml.safe_load(f)

def get_platform(config):
    # Сначала пробуем переменную окружения, иначе берем из settings.yaml
    return os.getenv("PLATFORM", config.get("platform", "android")).lower()

def check_ios_device():
    """Проверяем, виден ли iPhone для ios-deploy"""
    result = subprocess.run(["ios-deploy", "--detect"], capture_output=True, text=True)
    if result.returncode != 0 or not result.stdout.strip():
        raise RuntimeError("iPhone не обнаружен! Проверьте кабель и доверие к Mac.")
    # Берем первый UDID
    udid = result.stdout.strip().splitlines()[0]
    return udid

def get_driver():
    config = load_config()
    platform = get_platform(config)
    set_platform(platform)

    if platform == "ios":
        caps_config = config["ios"]

        # Если UDID не указан в конфиге, пробуем autodetect
        udid = caps_config.get("udid")
        if not udid:
            udid = check_ios_device()

        opts = XCUITestOptions()
        opts.platformName = caps_config["platformName"]
        opts.udid = udid
        opts.automationName = caps_config["automationName"]
        opts.app = caps_config["app"]
        opts.bundleId = caps_config.get("bundleId")

        opts.full_reset = True       # полностью переустанавливает приложение
        opts.no_reset = False
        opts.auto_accept_alerts = True
        opts.show_xcode_log = True
        opts.wda_launch_timeout = 120000   # 2 минуты для WDA
        opts.wda_connection_timeout = 120000
        opts.should_use_singleton_test_manager = False

        driver = WebDriver(command_executor="http://localhost:4723", options=opts)

    else:  # android
        caps_config = config["android"]
        opts = UiAutomator2Options()
        opts.platformName = caps_config["platformName"]
        opts.deviceName = caps_config["deviceName"]
        opts.automationName = caps_config["automationName"]
        opts.app = caps_config["app"]
        opts.app_package = caps_config.get("appPackage")
        opts.app_activity = caps_config.get("appActivity")

        # Настройки стабильной работы на Android
        opts.full_reset = False
        opts.no_reset = False
        opts.auto_grant_permissions = True

        driver = WebDriver(command_executor="http://localhost:4723", options=opts)

    return driver


def quit_driver(driver: WebDriver):
    """Корректное завершение сессии, включая WDA на iOS"""
    if driver:
        driver.quit()
        # Если iOS, убиваем зависший WebDriverAgent, чтобы UDID не терялся
        if isinstance(driver.capabilities.get("platformName"), str) and driver.capabilities.get("platformName").lower() == "ios":
            import os
            os.system("pkill -f WebDriverAgent")

from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ServicePage(BasePage):
    """Page Object del submenú Search."""

    _INVOKE_SERVICE = (AppiumBy.ACCESSIBILITY_ID, "Service")
    _ISOLATED_SERVICE = (AppiumBy.ACCESSIBILITY_ID, "Isolated Service Controller")

    def is_displayed(self) -> bool:
        """Verifica que la pantalla Search está visible."""
        return self.is_element_present(self._INVOKE_SERVICE)

    def go_to_isolated_services(self):
        """Navega a Invoke isolated y retorna IsolatedPage."""
        from pages.isolated_service_page import isolatedServicePage
        self.wait_and_click(self._ISOLATED_SERVICE)
        return isolatedServicePage(self.driver)

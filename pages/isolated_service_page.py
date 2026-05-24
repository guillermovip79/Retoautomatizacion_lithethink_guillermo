from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class isolatedServicePage(BasePage):
    """Page Object de la pantalla isoletd con checkboxes y botones."""

    _BOTON1 = (AppiumBy.ID, "io.appium.android.apis:id/start2")
    _CHECK1 = (AppiumBy.ID, "io.appium.android.apis:id/bind2")

    def is_displayed(self) -> bool:
        """Verifica que el checkbox 1 está visible."""
        return self.is_element_present(self._CHECK1)

    def select_boton1(self) -> "isolatedServicePage":
        """Selecciona el checkbox 1 si no está marcado."""
        self.wait_and_click(self._BOTON1)
        return self

    def select_check2_if_unchecked(self) -> "isolatedServicePage":
        """Selecciona el checkbox 2 si no está marcado."""
        check = self.wait_for_element(self._CHECK1)
        if not check.is_selected():
            check.click()
        return self
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class FragmentMenuPage(BasePage):
    # Selector para ingresar a la opción Menu desde la lista de Fragments
    _MENU_OPTION_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Menu")
    
    # Marcadores corregidos usando los IDs reales de tus capturas de Appium Inspector
    _CHECKBOX_FRAGMENT_1 = (AppiumBy.ID, "io.appium.android.apis:id/menu1")
    _CHECKBOX_FRAGMENT_2 = (AppiumBy.ID, "io.appium.android.apis:id/menu2")

    def enter_menu_options(self):
        # Uso de tu método nativo de base_page
        self.wait_and_click(self._MENU_OPTION_BUTTON)

    def select_fragment_1_checkbox(self):
        """Selecciona el primer checkbox si no está marcado."""
        if not self.is_checkbox_checked(self._CHECKBOX_FRAGMENT_1):
            self.wait_and_click(self._CHECKBOX_FRAGMENT_1)

    def select_fragment_2_checkbox(self):
        """Selecciona el segundo checkbox si no está marcado."""
        if not self.is_checkbox_checked(self._CHECKBOX_FRAGMENT_2):
            self.wait_and_click(self._CHECKBOX_FRAGMENT_2)

    def is_checkbox_checked(self, locator) -> bool:
        """Lee el atributo 'checked' usando tu método wait_for_element."""
        element = self.wait_for_element(locator)
        return element.get_attribute("checked") == "true"
    
    @property
    def is_checkbox_active(self) -> bool:
        """Valida si el primer fragmento quedó seleccionado (lo que busca el test)."""
        return self.is_checkbox_checked(self._CHECKBOX_FRAGMENT_1)

    @property
    def is_fragment_2_active(self) -> bool:
        return self.is_checkbox_checked(self._CHECKBOX_FRAGMENT_2)
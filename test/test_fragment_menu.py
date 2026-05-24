import allure
from pages.home_page import HomePage
from pages.Fragment_menu_page import FragmentMenuPage

@allure.feature("Navegación de Fragmentos")
@allure.story("Automatización de Selección de Menú y Checkboxes")
def test_select_fragment_menu_checkboxes(appium_driver):
    home = HomePage(appium_driver)
    fragment_menu = FragmentMenuPage(appium_driver)

    with allure.step("Paso 1: Navegar a la sección App -> Fragment"):
        home.go_to_fragment_section()

    with allure.step("Paso 2: Ingresar a la opción Menu"):
        fragment_menu.enter_menu_options()

    with allure.step("Paso 3: Seleccionar los elementos Checkbox disponibles"):
        fragment_menu.select_available_checkboxes()

    with allure.step("Paso 4: Validar el estado del Checkbox seleccionado"):
        assert fragment_menu.is_checkbox_active() is True, "El checkbox del menú del fragmento debió quedar seleccionado."
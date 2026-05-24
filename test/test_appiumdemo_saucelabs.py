"""
Tests de UI para ApiDemos — entorno SAUCE LABS.
Requiere variables de entorno: SAUCE_USERNAME y SAUCE_ACCESS_KEY.

Ejecutar:
    set SAUCE_USERNAME=ingeniero.viniegra@gmail.com
    set SAUCE_ACCESS_KEY=Al3v1p79#
    pytest test/test_apidemos_saucelabs.py -v --alluredir=allure-results
"""
import allure
import pytest
from scenarios import scenario_invoke_search_and_back_home, scenario_select_checks_and_back, scenario_select_checks_isolated_service, scenario_validate_fragment_menu_checks

pytestmark = pytest.mark.saucelabs


@allure.feature("AppiumDemos - Búsqueda")
@allure.story("Invoke Search y volver al Home")
@allure.tag("saucelabs")
def test_invoke_search_and_back_home_sl(driver_saucelabs):
    scenario_invoke_search_and_back_home(driver_saucelabs)


@allure.feature("AppiumDemos - Fragment")
@allure.story("Seleccionar checkboxes en Nesting Tabs y volver a Fragment")
@allure.tag("saucelabs")
def test_select_checks_and_back_sl(driver_saucelabs):
    scenario_select_checks_and_back(driver_saucelabs)


@allure.feature("ApiDemos - service")
@allure.story("Seleccionar checkboxes en check box2 y boton1 services")
@allure.tag("sauceslab")
def test_scenario_select_checks_isolated_service(driver_saucelabs):
    scenario_select_checks_isolated_service(driver_saucelabs)

@allure.feature("ApiDemos - Fragment")
@allure.story("Validar Checkboxes activos en submenú Menu")
@allure.tag("saucelabs")
def test_scenario_fragment_menu_checks_saucelabs(driver_saucelabs):
    # Ejecuta el escenario pasando el driver conectado a Sauce Labs
    scenario_validate_fragment_menu_checks(driver_saucelabs)
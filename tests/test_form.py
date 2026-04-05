import allure
import pytest
from pages.form_page import FormPage


@allure.feature("Форма на practice-automation.com")
class TestForm:

    @allure.story("Позитивный сценарий: успешная отправка формы")
    def test_submit_form_success(self, driver):
        with allure.step("Открыть страницу с формой"):
            page = FormPage(driver)
            page.open()

        with allure.step("Заполнить поля формы валидными данными"):
            page.fill_name("John Doe")
            page.fill_password("SecurePass123")
            page.fill_email("john.doe@example.com")
            page.select_drinks(["Milk", "Coffee"])
            page.select_color_yellow()
            page.select_automation_option()  # ← рандомный выбор (Yes/No/Undecided)
            page.fill_message_with_tools_info()

        with allure.step("Нажать Submit"):
            page.submit()

        with allure.step("Проверить alert с подтверждением"):
            alert_text = page.get_alert_text()
            assert alert_text == "Message received!"
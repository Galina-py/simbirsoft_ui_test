import random
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class FormPage:
    # Локаторы элементов
    NAME_FIELD = (By.ID, "name-input")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "input[type='password']")
    EMAIL_FIELD = (By.ID, "email")
    DRINK_MILK = (By.ID, "drink2")
    DRINK_COFFEE = (By.ID, "drink3")
    COLOR_YELLOW = (By.ID, "color3")
    AUTOMATION_DROPDOWN = (By.ID, "automation")
    MESSAGE_FIELD = (By.ID, "message")
    SUBMIT_BUTTON = (By.ID, "submit-btn")
    TOOLS_LIST = (By.XPATH, "//label[text()='Automation tools']/following-sibling::ul/li")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get("https://practice-automation.com/form-fields/")
        return self

    # Page Factory через @property
    @property
    def name_field(self):
        return self.wait.until(EC.presence_of_element_located(self.NAME_FIELD))

    @property
    def password_field(self):
        return self.wait.until(EC.presence_of_element_located(self.PASSWORD_FIELD))

    @property
    def email_field(self):
        return self.wait.until(EC.presence_of_element_located(self.EMAIL_FIELD))

    @property
    def drink_milk(self):
        return self.wait.until(EC.element_to_be_clickable(self.DRINK_MILK))

    @property
    def drink_coffee(self):
        return self.wait.until(EC.element_to_be_clickable(self.DRINK_COFFEE))

    @property
    def color_yellow(self):
        return self.wait.until(EC.element_to_be_clickable(self.COLOR_YELLOW))

    @property
    def automation_dropdown(self):
        return self.wait.until(EC.presence_of_element_located(self.AUTOMATION_DROPDOWN))

    @property
    def message_field(self):
        return self.wait.until(EC.presence_of_element_located(self.MESSAGE_FIELD))

    @property
    def submit_button(self):
        return self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))

    @property
    def tools_list(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.TOOLS_LIST))

    # Методы с Fluent интерфейсом
    def fill_name(self, name):
        self.name_field.clear()
        self.name_field.send_keys(name)
        return self

    def fill_password(self, password):
        self.password_field.clear()
        self.password_field.send_keys(password)
        return self

    def fill_email(self, email):
        self.email_field.clear()
        self.email_field.send_keys(email)
        return self

    def select_drinks(self, drinks):
        if "Milk" in drinks:
            el = self.drink_milk
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
            time.sleep(0.5)
            self.wait.until(EC.element_to_be_clickable(self.DRINK_MILK))
            el.click()
            print("Milk selected")

        if "Coffee" in drinks:
            el = self.drink_coffee
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
            time.sleep(0.5)
            self.wait.until(EC.element_to_be_clickable(self.DRINK_COFFEE))
            el.click()
            print("Coffee selected")

        return self

    def select_color_yellow(self):
        el = self.color_yellow
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        time.sleep(0.5)
        self.wait.until(EC.element_to_be_clickable(self.COLOR_YELLOW))
        el.click()
        print("Yellow selected")
        return self

    def select_automation_option(self, visible_text=None):
        dropdown = self.automation_dropdown
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
        time.sleep(0.5)

        if visible_text is None:
            options = ["Yes", "No", "Undecided"]
            visible_text = random.choice(options)

        Select(dropdown).select_by_visible_text(visible_text)
        print(f"Automation option selected: {visible_text}")
        return self

    def get_tools_info(self):
        tools_elements = self.tools_list
        tools = [el.text.strip() for el in tools_elements if el.text.strip()]
        if not tools:
            return 0, ""
        longest = max(tools, key=len)
        return len(tools), longest

    def fill_message_with_tools_info(self):
        count, longest_tool = self.get_tools_info()
        text = f"{count} {longest_tool}"
        self.message_field.send_keys(text)
        print(f"Message filled: {text}")
        return self

    def submit(self):
        el = self.submit_button
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        time.sleep(0.5)
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))
        el.click()
        print("Submit clicked")
        return self

    def get_alert_text(self):
        alert = self.wait.until(EC.alert_is_present())
        text = alert.text
        print(f"Alert text: {text}")
        time.sleep(2)
        alert.accept()
        return text
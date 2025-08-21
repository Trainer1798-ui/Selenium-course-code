from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from page_objects.BasePage import BasePage


class ExceptionPage(BasePage):
    __url = "https://practicetestautomation.com/practice-test-exceptions/"
    __add_button = (By.ID, "add_btn")
    __row1_input_element = (By.XPATH, "//div[@id='row1']/input")
    __row2_input_element = (By.XPATH, "//div[@id='row2']/input")
    __row1_save_button = (By.XPATH, "//div[@id='row1']/button[@name='Save1']")
    __row2_save_button = (By.XPATH, "//div[@id='row2']/button[@name='Save2']")
    __confirmation_element = (By.ID, "confirmation")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open(self):
        super()._open_url(self.__url)

    def add_second_row(self):
        super()._click(self.__add_button)
        super()._wait_until_element_is_visible(self.__row2_input_element)

    def is_row2_displayed(self) -> bool:
        return super()._is_displayed(self.__row2_input_element)

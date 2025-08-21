import pytest
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestExceptions:
    @pytest.mark.exceptions
    def test_no_such_element_exception(self, driver):
        pass

        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")

        # Click Add button
        add_button = driver.find_element(By.ID, "add_btn")
        add_button.click()

        wait = WebDriverWait(driver, 10)
        row2_input_element = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@id='row2']/input")))

        # Verify Row 2 input field is displayed
        assert row2_input_element.is_displayed(), "Row 2 input should be displayed, but its not"

    @pytest.mark.exceptions
    def test_element_not_interactable_exception(self, driver):
        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")

        # Click Add button
        add_button = driver.find_element(By.ID, "add_btn")
        add_button.click()

        # Wait for the second row to load
        wait = WebDriverWait(driver, 10)
        row2_input_element = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@id='row2']/input")))

        # Type text into the second input field
        row2_input_element.send_keys("burger")

        # Push Save button using locator By.name(“Save”)
        ##save_button = driver.find_element(By.name, "Save")
        ##save_button.click()

        driver.find_element(By.XPATH, "//div[@id='row2']/button[@name='Save']").click()

        # Verify text saved
        confirmation_element = wait.until(EC.visibility_of_element_located((By.ID, "confirmation")))
        confirmation_message = confirmation_element.text
        assert confirmation_message == "Row 2 was saved", "confirmation message is not expected"

    @pytest.mark.exceptions
    def test_element_state_exception(self, driver):
        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")

        # Clear input field
        row1_edit_button = driver.find_element(By.ID, "edit_btn")
        row1_edit_button.click()

        row1_input_element = driver.find_element(By.XPATH, "//div[@id='row1']/input")
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(row1_input_element))
        row1_input_element.clear()

        # Type text into the input field
        row1_input_element.send_keys("jelly")
        row1_save_button = driver.find_element(By.ID, "save_btn")
        row1_save_button.click()

        # Verify text changed

        confirmation_element = wait.until(EC.visibility_of_element_located((By.ID, "confirmation")))
        confirmation_message = confirmation_element.text
        assert confirmation_message == "Row 1 was saved", "confirmation message is not expected"

        # text = row1_input_element.get_attribute("value")
        # assert text == "jelly", "Expected jelly, but got" + text

    @pytest.mark.exceptions
    def test_element_state_exception(self, driver):
        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")

        # Push add button
        add_button = driver.find_element(By.ID, "add_btn")
        add_button.click()

        # Verify instruction text element is no longer displayed
        wait = WebDriverWait(driver, 10)
        assert wait.until(EC.invisibility_of_element_located(
            (By.ID, "instructions")), "Instruction text element should not be displayed")

    @pytest.mark.exceptions
    @pytest.mark.debug
    def test_timeout_exception(self, driver):
        pass

        # Open page
        driver.get("https://practicetestautomation.com/practice-test-exceptions/")

        # Click Add button
        add_button = driver.find_element(By.ID, "add_btn")
        add_button.click()

        # Wait for 3 seconds for the second input field to be displayed
        wait = WebDriverWait(driver, 6)
        row2_input_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@id='row2']/input")))

        # Verify Row 2 input field is displayed
        assert row2_input_element.is_displayed(), "Row 2 input should be displayed, but its not"

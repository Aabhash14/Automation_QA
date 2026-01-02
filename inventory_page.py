from selenium.webdriver.common.by import By
import time

class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    def add_item_to_cart(self, item_name):
        self.driver.find_element(By.ID, "inventory_container")

        item = self.driver.find_element(
            By.XPATH,
            f"//div[contains(@class,'inventory_item_name') and contains(text(),'{item_name}')]"
        )

        item.find_element(
            By.XPATH, "./ancestor::div[contains(@class,'inventory_item')]//button"
        ).click()

    def get_cart_count(self):
        # Count REMOVE buttons instead of badge
        remove_buttons = self.driver.find_elements(
            By.XPATH, "//button[text()='Remove']"
        )
        return len(remove_buttons)

    def open_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    def logout(self):
        # Open menu
        self.driver.find_element(By.ID, "react-burger-menu-btn").click()
        time.sleep(2)
        # Click logout
        self.driver.find_element(By.ID, "logout_sidebar_link").click()
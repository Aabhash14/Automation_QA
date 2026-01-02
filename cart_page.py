from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def remove_item(self, item_name):
        # Ensure cart page is loaded
        self.driver.find_element(By.CLASS_NAME, "cart_item")

        item = self.driver.find_element(
            By.XPATH,
            f"//div[contains(@class,'inventory_item_name') and contains(text(),'{item_name}')]"
        )

        item.find_element(
            By.XPATH, "./ancestor::div[contains(@class,'cart_item')]//button"
        ).click()

    def get_cart_items(self):
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        return [item.text for item in items]

    def get_cart_count(self):
        badge = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        return int(badge[0].text) if badge else 0

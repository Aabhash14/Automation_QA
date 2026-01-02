from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from login_helper import login_as_standard_user
from inventory_page import InventoryPage
from cart_page import CartPage
from selenium.webdriver.common.by import By

import time

# Setup
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.implicitly_wait(10)

login_as_standard_user(driver)
time.sleep(5)

inventory = InventoryPage(driver)

inventory.add_item_to_cart("Sauce Labs Backpack")
time.sleep(3)
inventory.add_item_to_cart("Sauce Labs Bike Light")
time.sleep(3)
assert inventory.get_cart_count() == 2
print("Exact Number displayed in cart!!")

# Navigate to cart
inventory.open_cart()

cart = CartPage(driver)
time.sleep(2)
# Remove one product
cart.remove_item("Sauce Labs Bike Light")

# Verify cart count updated to 1
assert cart.get_cart_count() == 1
time.sleep(2)
# Verify correct item remains
items = cart.get_cart_items()
assert "Sauce Labs Backpack" in items
assert "Sauce Labs Bike Light" not in items
time.sleep(2)

# Logout
inventory.logout()

# Validate user is back on login page
assert driver.find_element(By.ID, "user-name").is_displayed()
assert "saucedemo.com" in driver.current_url

time.sleep(2)
driver.quit()

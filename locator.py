#locator.py 

# Import necessary modules
from selenium.webdriver.common.by import By

# Define locator for each page

class LoginPageLocators:
    LOGIN_BUTTON = (By.ID, "login-button")

class InventoryPageLocators:
    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-sauce-labs-bike-light")

class HeaderLabelLocators:
    SHOPING_CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

class CartPageLocators:
    CART_BUTTON = (By.ID, "shopping_cart_container")
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    REMOVE_BUTTON = (By.ID, "remove-sauce-labs-bike-light")
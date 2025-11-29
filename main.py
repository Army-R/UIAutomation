#main.py

# Import necessary modules
from selenium import webdriver
import unittest
import page

# Create a test case class
class SaucedemoTest(unittest.TestCase):
    # Set up method to initialize the WebDriver
    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.get("https://www.saucedemo.com/")
    
    # Purchase test case
    def test_purchase(self):
        # Login in the website
        login_page = page.LoginPage(self.driver)
        login_page.username = "standard_user"
        login_page.password = "secret_sauce"
        login_page.click_login_button()
        self.assertTrue(login_page.is_url_matches())
        
        # Add item to the cart 
        inventory_page = page.InventoryPage(self.driver)
        inventory_page.click_add_to_cart_button()

        # Validate badge and count displays on the cart icon
        header_label = page.HeaderLabel(self.driver)
        self.assertTrue(header_label.is_shopping_cart_badge_displayed())

        # Go to the cart page, validate the item is present and remove it
        cart_page = page.CartPage(self.driver)
        cart_page.click_cart_button()
        self.assertTrue(cart_page.is_url_matches())
        self.assertTrue(cart_page.is_cart_item_displayed())
        cart_page.click_remove_button()

    # Clean up method to close the WebDriver
    def tearDown(self):
        self.driver.quit()

# Only run the tests if this file is executed directly
if __name__ == "__main__":
    unittest.main()
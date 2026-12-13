from selenium.webdriver.common.by import By


class InventoryPage:
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

    def get_title(self):
        return self.driver.find_element(*self.TITLE).text

    def get_item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def add_to_cart(self, item_id):
        self.driver.find_element(By.ID, "add-to-cart-" + item_id).click()

    def remove_from_cart(self, item_id):
        self.driver.find_element(By.ID, "remove-" + item_id).click()

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        if len(badges) == 0:
            return 0
        return int(badges[0].text)

    def open_cart(self):
        self.driver.find_element(*self.CART_LINK).click()
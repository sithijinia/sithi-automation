from selenium.webdriver.common.by import By


class CartPage:
    TITLE = (By.CLASS_NAME, "title")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_BUTTON = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        # ✅ Cart পাতা খুলেছে কিনা নিশ্চিত হই (checkout বোতাম শুধু এই পাতায় আছে)
        self.driver.find_element(*self.CHECKOUT_BUTTON)

    def get_title(self):
        return self.driver.find_element(*self.TITLE).text

    def get_item_names(self):
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        names = []
        for e in elements:
            names.append(e.text)
        return names

    def get_item_count(self):
        return len(self.get_item_names())

    def remove_item(self, item_id):
        self.driver.find_element(By.ID, "remove-" + item_id).click()

    def continue_shopping(self):
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def go_to_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
from selenium.webdriver.common.by import By


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        # ✅ Checkout পাতা খুলেছে কিনা নিশ্চিত হই (first-name ঘর শুধু এই পাতায় আছে)
        self.driver.find_element(*self.FIRST_NAME)

    def fill_info(self, first, last, postal):
        self.driver.find_element(*self.FIRST_NAME).send_keys(first)
        self.driver.find_element(*self.LAST_NAME).send_keys(last)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(postal)

    def continue_checkout(self):
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def get_error(self):
        return self.driver.find_element(*self.ERROR).text

    def get_subtotal(self):
        return self.driver.find_element(*self.SUBTOTAL).text

    def finish(self):
        self.driver.find_element(*self.FINISH_BUTTON).click()

    def get_complete_message(self):
        return self.driver.find_element(*self.COMPLETE_HEADER).text
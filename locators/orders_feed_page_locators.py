from selenium.webdriver.common.by import By


class OrdersFeedPageLocators:
    COMPLETED_ALL_TIME_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    COMPLETED_TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_PROGRESS_ORDERS = (By.CSS_SELECTOR, "ul[class*='OrderFeed_orderListReady']")


    @staticmethod
    def order_number_in_progress(order_number):
        return (By.XPATH,
            f"//ul[contains(@class, 'OrderFeed_orderListReady')]"
            f"//li[contains(., '{order_number}')]"
        )

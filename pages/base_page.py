import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Ожидаю появления элемента')
    def find_element_with_wait(self, locator):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator)

    @allure.step('Кликаю на элемент')
    def click_element_with_wait(self, locator):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.find_element(*locator).click()

    @allure.step('Кликаю на элемент через JavaScript')
    def click_element_with_js(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Ожидаю перехода на страницу')
    def wait_for_url(self, url):
        WebDriverWait(self.driver, 10).until(
            EC.url_to_be(url)
        )

    @allure.step('Получаю текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Прокручиваю до элемента')
    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",element)

    @allure.step('Ожидаю исчезновения элемента')
    def wait_for_element_to_disappear(self, locator):
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step('Ввожу текст в поле')
    def set_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step('Перетаскиваю элемент')
    def drag_and_drop_with_js(self, draggable_locator, droppable_locator):
        draggable = self.find_element_with_wait(draggable_locator)
        droppable = self.find_element_with_wait(droppable_locator)

        self.driver.execute_script(
            """
            const source = arguments[0];
            const target = arguments[1];

            const dataTransfer = new DataTransfer();

            source.dispatchEvent(new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('dragenter', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('dragover', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            source.dispatchEvent(new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));
            """,
            draggable,
            droppable
        )

    @allure.step('Ожидаю изменения текста элемента')
    def wait_for_text_to_change(self, locator, old_text):
        WebDriverWait(self.driver, 10).until(
            lambda driver:
            driver.find_element(*locator).text
            and driver.find_element(*locator).text != old_text
    )

    @allure.step('Открываю страницу')
    def open_page(self, url):
        self.driver.get(url)

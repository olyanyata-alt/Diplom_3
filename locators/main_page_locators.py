from selenium.webdriver.common.by import By


class MainPageLocators:
    BUTTON_CONSTRUCTOR = (By.XPATH, "//*[text()='Конструктор']")
    BUTTON_ORDERS_FEED = (By.XPATH, "//*[text()='Лента Заказов']")
    TITLE_CONSTRUCTOR = (By.XPATH, "//h1[text()='Соберите бургер']")
    BUN_INGREDIENT = (By.XPATH, "//p[text()='Краторная булка N-200i']")
    SAUCE_INGREDIENT = (By.XPATH, "//p[text()='Соус фирменный Space Sauce']")
    FILLING_INGREDIENT = (By.XPATH, "//p[text()='Говяжий метеорит (отбивная)']")
    MODAL_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR,"button[class*='Modal_modal__close']")
    BUTTON_LOGIN_TO_ACCOUNT = (By.XPATH, "//button[text()='Войти в аккаунт']")
    BUTTON_PLACE_ORDER = (By.XPATH,"//button[text()='Оформить заказ']")
    BUN_INGREDIENT_CARD = (By.XPATH, "//a[@draggable='true'][.//p[text()='Краторная булка N-200i']]")
    SAUCE_INGREDIENT_CARD = (By.XPATH,"//a[@draggable='true'][.//p[text()='Соус фирменный Space Sauce']]")
    FILLING_INGREDIENT_CARD = (By.XPATH,"//a[@draggable='true'][.//p[text()='Говяжий метеорит (отбивная)']]")
    CONSTRUCTOR_DROP_ZONE = ( By.CSS_SELECTOR, "section[class*='BurgerConstructor_basket']")
    BUN_COUNTER = (By.XPATH,"//p[text()='Краторная булка N-200i']/parent::a//p[contains(@class, 'counter_counter__num')]")
    ORDER_NUMBER = (By.XPATH,"//p[text()='идентификатор заказа']/preceding-sibling::h2")

    @staticmethod
    def ingredient_name_in_modal(name):
        return (By.XPATH,f"//div[contains(@class, 'Modal_modal__contentBox')]//p[text()='{name}']")

   

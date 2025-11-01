from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class BasePage:
    """
    Общий родительский класс для всех страниц приложения
    """
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, timeout)

    def get(self, locator):
        """
        Ожидание и возврат найденного элемента
        """
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """
        Клик по элементу
        """
        elem = self.get(locator)
        elem.click()

    def fill(self, locator, value: str):
        """
        Ввод текста в поле
        """
        field = self.get(locator)
        field.clear()
        field.send_keys(value)

    def read(self, locator):
        """
        Получение текста элемента
        """
        return self.get(locator).text
    
    def visible(self, locator, timeout=10) -> bool:
        """
        Проверка видимости элемента с ожиданием
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except:
            return False
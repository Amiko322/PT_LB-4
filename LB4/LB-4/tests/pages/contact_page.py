from selenium.webdriver.common.by import By
from .base_page import BasePage


class ContactPage(BasePage):
    """
    Страница формы обратной связи"
    """
    FIELD_NAME = (By.ID, "name")
    FIELD_EMAIL = (By.ID, "email")
    FIELD_MESSAGE = (By.ID, "message")
    BUTTON_SUBMIT = (By.ID, "submit-btn")
    ALERT_SUCCESS = (By.ID, "success-message")
    ALERT_ERROR = (By.ID, "error-message")

    PAGE_URL = "http://localhost:5173"

    def open_page(self):
        """
        Открывает страницу формы
        """
        self.driver.get(self.PAGE_URL)

    def input_name(self, value: str):
        """
        Ввод имени пользователя
        """
        self.fill(self.FIELD_NAME, value)

    def input_email(self, value: str):
        """
        Ввод email
        """
        self.fill(self.FIELD_EMAIL, value)

    def input_message(self, value: str):
        """
        Ввод текста сообщения
        """
        self.fill(self.FIELD_MESSAGE, value)

    def send_form(self):
        """
        Кликает по кнопке отправки
        """
        self.click(self.BUTTON_SUBMIT)

    def success_visible(self) -> bool:
        """
        Проверяет наличие уведомления об успешной отправке
        """
        return self.visible(self.ALERT_SUCCESS)

    def error_visible(self) -> bool:
        """
        Проверяет наличие уведомления об ошибке
        """
        return self.visible(self.ALERT_ERROR, timeout=5)

    def read_error(self) -> str:
        """
        Возвращает текст ошибки
        """
        return self.read(self.ALERT_ERROR)
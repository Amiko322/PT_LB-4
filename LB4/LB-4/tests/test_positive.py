from pages.contact_page import ContactPage


class TestContactFormPositive:
    """
    Проверка корректной работы при валидных данных
    """

    def test_form_submission_success(self, driver):
        """
        Отправка формы с корректными данными
        """
        page = ContactPage(driver)
        page.open_page()

        page.input_name("Миколяй Антон")
        page.input_email("a.mikolyay@yandex.ru")
        page.input_message("Хочу уточнить детали по вашим услугам.")
        page.send_form()

        assert page.success_visible(), "Сообщение об успешной отправке не отображается"
from pages.contact_page import ContactPage


class TestContactFormNegative:
    """
    Проверка ошибок при неверных данных
    """
    def test_empty_name_field(self, driver):
        """
        Попытка отправить форму без имени
        """
        page = ContactPage(driver)
        page.open_page()

        page.input_email("test@example.com")
        page.input_message("Сообщение без имени.")
        page.send_form()

        assert page.error_visible(), "Сообщение об ошибке не появилось"
        assert "имя" in page.read_error().lower(), "Текст ошибки не соответствует ожиданию"

    def test_invalid_email_format(self, driver):
        """
        Попытка отправить форму с некорректным email
        """
        page = ContactPage(driver)
        page.open_page()

        page.input_name("Миколяй Антон")
        page.input_email("liza-vl-ya")
        page.input_message("Тестовое сообщение")
        page.send_form()

        assert page.error_visible(), "Ошибка не отображается при неверном email"
        assert "email" in page.read_error().lower(), "Текст ошибки не содержит указания на email"
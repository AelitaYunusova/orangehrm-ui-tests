import pytest


@pytest.mark.e2e
@pytest.mark.smoke
def test_invalid_login_then_success_and_logout(login_page, dashboard_page):
    # Открыть страницу авторизации
    login_page.open()
    # Войти с неверными учётными данными
    login_page.login_with_invalid_credentials()
    # Проверить сообщение об ошибке
    login_page.should_show_invalid_credentials_error()
    # Войти под администратором
    login_page.login_as_admin()
    # Убедиться, что открыт дашборд
    dashboard_page.should_be_opened()
    # Выйти из системы
    dashboard_page.logout()
    # Убедиться, что снова открыта страница логина
    login_page.should_be_opened()

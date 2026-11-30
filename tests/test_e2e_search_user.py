import pytest


@pytest.mark.e2e
def test_search_system_user_and_reset_filters(login_page, dashboard_page, admin_page):
    # Открыть страницу авторизации
    login_page.open()
    # Войти под администратором
    login_page.login_as_admin()
    # Убедиться, что открыт дашборд
    dashboard_page.should_be_opened()
    # Перейти в раздел Admin
    dashboard_page.open_admin()
    # Убедиться, что открыт список системных пользователей
    admin_page.should_be_opened()
    # Найти пользователя Admin
    admin_page.search_admin_user()
    # Проверить, что пользователь найден
    admin_page.should_show_admin_user()
    # Сбросить фильтр поиска
    admin_page.reset_search()
    # Проверить, что поле Username очищено
    admin_page.should_reset_username_filter()
    # Выйти из системы
    dashboard_page.logout()
    # Убедиться, что открыта страница логина
    login_page.should_be_opened()

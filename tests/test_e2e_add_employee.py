import pytest


@pytest.mark.e2e
def test_add_employee_and_find_in_pim_list(login_page, dashboard_page, pim_page):
    # Открыть страницу авторизации
    login_page.open()
    # Войти под администратором
    login_page.login_as_admin()
    # Перейти в раздел PIM
    dashboard_page.open_pim()
    # Убедиться, что открыт список сотрудников
    pim_page.should_be_opened()
    # Открыть форму добавления сотрудника
    pim_page.open_add_employee_form()
    # Заполнить данные нового сотрудника
    pim_page.fill_new_employee()
    # Сохранить сотрудника
    pim_page.save_employee()
    # Проверить, что открылась карточка с сохранёнными данными
    pim_page.should_open_personal_details()
    # Вернуться к списку сотрудников
    pim_page.open_employee_list()
    # Найти созданного сотрудника по табельному номеру
    pim_page.search_created_employee()
    # Проверить, что сотрудник есть в результатах поиска
    pim_page.should_find_created_employee()

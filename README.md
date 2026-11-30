# UI-автотесты OrangeHRM

E2E-автотесты для демо-стенда
[OrangeHRM](https://opensource-demo.orangehrmlive.com)
на **Python + pytest + Selenium + Page Object**.

Покрыты ключевые пользовательские сценарии:

- неуспешный и успешный логин, выход из системы;
- создание сотрудника в PIM и поиск в списке;
- поиск системного пользователя в Admin и сброс фильтров.

Проверки живут в методах Page Object; в тестах только шаги и комментарии.
Данные стенда и учёток — в `properties/`.

## Что нужно

1. **Windows**
2. **Python 3.10+** ([python.org](https://www.python.org/downloads/)) — при установке включите *Add python.exe to PATH*
3. **Яндекс.Браузер** ([browser.yandex.ru](https://browser.yandex.ru/)) — браузер по умолчанию для тестов  
   (опционально можно запускать в Google Chrome)

## Установка и запуск (пошагово)

### 1. Скачать репозиторий

```powershell
git clone <URL-репозитория>
cd orangehrm-ui-tests
```

Или скачайте ZIP на GitHub → *Code → Download ZIP* и распакуйте.

### 2. Создать виртуальное окружение

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

После активации в начале строки терминала появится `(.venv)`.

### 3. Установить зависимости

```powershell
pip install -r requirements.txt
```

### 4. Проверить настройки браузера

Файл `properties/config.properties`:

```properties
browser=yandex
yandex.binary=C:\Program Files\Yandex\YandexBrowser\Application\browser.exe
yandex.chromedriver=154
```

- Если Яндекс установлен в другую папку — поправьте `yandex.binary`.
- `yandex.chromedriver` — полный номер ChromeDriver из
  [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/).  
  Если после обновления Яндекса тесты падают с `SessionNotCreatedException`,
  в ошибке будет `Current browser version is 154.0.8037.xxxx` — подберите
  ближайшую версию chromedriver той же ветки (например `154.0.8037.92`)
  и пропишите её в `yandex.chromedriver`.

### 5. Запустить тесты

Из корня проекта:

```powershell
pytest
```

Или из папки `tests`:

```powershell
cd tests
pytest
```

## Полезные команды

```powershell
# только smoke
pytest -m smoke

# конкретный файл
pytest tests/test_e2e_login_logout.py -v

# Google Chrome вместо Яндекса
pytest --browser chrome

# headless (без окна браузера)
pytest --headless true

# свой URL стенда
pytest --base-url https://opensource-demo.orangehrmlive.com
```

## Структура проекта

```
orangehrm-ui-tests/
├── tests/              # E2E-сценарии
├── pages/              # Page Object (действия и проверки)
├── locators/           # локаторы элементов
├── fixtures/           # pytest-фикстуры (драйвер, страницы, конфиг)
├── core/               # фабрика драйвера, опции pytest
├── properties/         # config.properties, testdata.properties
├── reports/screenshots # скриншоты упавших тестов
├── pytest.ini
└── requirements.txt
```

## Если что-то не работает

| Проблема | Что сделать |
|----------|-------------|
| `No module named 'webdriver_manager'` | Активируйте `.venv` и снова `pip install -r requirements.txt` |
| `Яндекс.Браузер не найден` | Установите Яндекс или укажите путь в `yandex.binary` |
| `ChromeDriver only supports Chrome version …` | Обновите `yandex.chromedriver` под major из текста ошибки |
| Тесты долго висят / timeout на логине | Проверьте интернет и доступность [демо-стенда](https://opensource-demo.orangehrmlive.com) |

Скриншоты упавших тестов: `reports/screenshots/`.

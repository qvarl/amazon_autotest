<h1 >Проект автоматизации UI для сайта <a href="https://www.amazon.com">Amazon.com</a></h1>
<p align="center">
<img  src="images/screenshots/amazon.png">
</p>

## Содержание 🧾

* <a href="#description">Описание</a>
* <a href="#tools">Технологии и инструменты</a>
* <a href="#cases">Реализованные проверки</a>
* <a href="#console">Запуск тестов из терминала</a>
* <a href="#jenkins">Запуск тестов в Jenkins</a>
* <a href="#allure">Отчеты в Allure Report</a>
* <a href="#telegram">Уведомления в Telegram с использованием бота</a>
* <a href="#selenoid">Пример прогона теста в Selenoid</a>

<a id="description"></a>
## Описание 💬

Данный проект состоит из автоматизированных UI-тестов для веб-сайта [amazon.com](https://www.amazon.com/)

<a id="tools"></a>
## Технологии и инструменты 🧰

<div align="center">
<a href="https://www.jetbrains.com/pycharm/"><img alt="PyCharm" height="50" src="images/logo/PyCharm.png" width="50"/></a>
<a href="https://github.com/"><img alt="GitHub" height="50" src="images/logo/GH.png" width="50"/></a>
<a href="https://www.python.org/"><img alt="Python" height="50" src="images/logo/Python.png" width="50"/></a>
<a href="https://python-poetry.org/"><img alt="Poetry" height="50" src="images/logo/Poetry.png" width="50"/></a>
<a href="https://docs.pytest.org/en/stable/"><img alt="Pytest" height="50" src="images/logo/Pytest.png" width="50"/></a>
<a href="https://playwright.dev/"><img alt="Playwright" height="50" src="images/logo/Playwright.png" width="50"/></a>
<a href="https://aerokube.com/selenoid/"><img alt="Selenoid" height="50" src="images/logo/Selenoid.png" width="45"/></a>
<a href="https://www.jenkins.io/"><img alt="Jenkins" height="50" src="images/logo/Jenkins.png" width="40"/></a>
<a href="https://github.com/allure-framework/"><img alt="Allure Report" height="50" src="images/logo/Allure.png" width="50"/></a>
<a href="https://telegram.org/"><img alt="Telegram" height="50" src="images/logo/Tg.png" width="50"/></a>
</div>


Автотесты написаны на <code>Python</code> с использованием <code>Pytest</code> и <code>Poetry</code>.
Для UI-тестов использован фреймворк <code>Playwright</code>.
Запуск тестов можно осуществлять локально или с помощью <code>Selenoid</code>.
Также реализована сборка в <code>Jenkins</code> с формированием отчета в <code>Allure</code> и отправкой уведомления с результатами в <code>Telegram</code> после завершения прогона.

Allure-отчет включает в себя:

* шаги выполнения тестов;
* скриншот страницы в браузере в момент окончания автотеста, при его падении;
* Page Source, при падении теста;
* логи браузерной консоли;
* видео выполнения автотеста.

<a id="cases"></a>
## Реализованные проверки 🕵️‍♂️
- ✓ Проверка поиска при вводе id товара

- ✓ Проерка авторизации по невалидному email

- ✓ Проверка изменения пользовательских предпочтений

- ✓ Проверка прехода на главную страницу при нажатии на логотип

<a id="console"></a>
##  Запуск тестов из терминала 🚀
### Локальный запуск тестов

```
poetry run pytest
```

### Удаленный запуск тестов

```
IS_SELENOID=true \
HEADLESS=true \
BROWSER=firefox \
BROWSER_VERSION=1.66.0 \
SCREEN_RESOLUTION=1920x1080x24 \
pytest

```

> `IS_SELENOID` - где запускать тесты: false — локально на вашем компьютере, true — удалённо на сервере Selenoid. (_по умолчанию - <code>False</code>_).
> 
> `HEADLESS` - показывать ли окно браузера: false — открыть видимое окно на экране, true — запускать без окна. (_по умолчанию - <code>False</code>_).
> 
> `BROWSER` - наименование браузера (_по умолчанию - <code>chromium</code>_).
> 
> `BROWSER_VERSION` - версия браузера (_по умолчанию - <code>1.66.0</code>_).
>
> `SCREEN_RESOLUTION` - размер окна браузера (_по умолчанию - <code>1920x1080x24</code>_).

<a id="jenkins"></a>
## Запуск тестов в [Jenkins](https://jenkins.qa.guru/job/001-form_homework-QA/) <img src="images/logo/Jenkins.png" width="35" height="35"/>
Для запуска сборки необходимо перейти в раздел **Собрать с параметрами**, после чего необходимо указать параметры для сборки (путем выбора из списка или прямым указанием значения) и нажать кнопку **Собрать**.

<p align="center">
<img  src="images/screenshots/Jenkins.png">
</p>

<a id="allure"></a>
## Отчеты в Allure Report <img src="images/logo/Allure.png" width="35" height="35"/>
### Основное окно

<p align="center">
<img src="images/screenshots/img.png">
</p>

### Тесты

<p align="center">
<img src="images/screenshots/img_1.png">
</p>

### Графики

<p align="center">
<img src="images/screenshots/img_2.png">
</p>

<a id="telegram"></a>
## Уведомления в Telegram с использованием бота <img src="images/logo/TG.png" width="35" height="35"/>
<p align="center">
<img src="images/screenshots/img_3.png">
</p>

<a id="selenoid"></a>
## Пример прогона теста в [Selenoid](https://aerokube.com/selenoid/) <img src="images/logo/Selenoid.png" width="35" height="35"/>

> К каждому тесту в отчете прилагается видео
<p align="center">
  <img title="Selenoid Video" src="images/video/test.gif">
</p>
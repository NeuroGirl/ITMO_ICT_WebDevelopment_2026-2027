# Лабораторная работа №2: Работа с сокетами в Python

------------------------------------------

## 1. Выполнение практических заданий

В папке `practical_works/simple_django_web_project` приведен весь код решения практического задания Лабораторной 2, четкое разбиение результатов по практическим заданиям будет здесь

## 1.1 Практическое занятие №2.1

1) Установите Django любым доступным способом.

- Был установлен через командную строку командами:

```
py -m venv tutorial-env
tutorial-env\Scripts\activate.bat
pip install django
django-admin startproject django_project_suslikova
cd django_project_suslikova
python manage.py startapp project_first_app
```

2) Cоздайте модель

Код в файле `models.py`

3) Cоздайте и примените миграции

```
python manage.py makemigrations
python manage.py migrate
```

По результату выполнения команд создалась папка migrations и инересующий нас файл `0001_initial.py`

4) Зарегистрируйте все таблицы модели в admin.py приложения. Создайте суперпользователя.

Код в файле `admin.py`

```
from django.contrib import admin
from .models import Car, DriverLicense, Owner, Ownership


admin.site.register([Owner, Car, Ownership, DriverLicense])
```
Создаем суперпользователя c именем admin и паролем приемлемой сложности (1234password5678)

```
python manage.py createsuperuser
```
![Результат Практического задания 2.1 4](images/subtask1.png)

Запустите сервер и войдите в панель администратора

![Результат Практического задания 2.1 4](images/subtask2.png)

![Результат Практического задания 2.1 4](images/subtask3.png)

Добавьте двух владельцев автомобилей и 4 автомобиля. Свяжите каждого владельца минимум с тремя автомобилями так, чтобы не было пересечений по датам владения и продажи.

![Результат Практического задания 2.1 4](images/subtask4.png)

![Результат Практического задания 2.1 4](images/subtask5.png)

![Результат Практического задания 2.1 4](images/subtask6.png)

5) Создайте в views.py представление, которое выводит из базы данных информацию о владельце автомобиля по его идентификатору.

Код в файле `views.py`

```
from django.shortcuts import get_object_or_404, render

from .models import Owner


def owner_detail(request, owner_id):
    owner = get_object_or_404(Owner, pk=owner_id)
    return render(request, "owner.html", {"owner": owner})
```
Он ищет Владельца по айди и возвращает ощибку 404 если Владельца с таким айди нет

Создаем шаблон templates/owner.html:

```
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <title>Владелец автомобиля</title>
</head>
<body>
    <h1>Владелец автомобиля</h1>
    <p>ID: {{ owner.id_owner }}</p>
    <p>Фамилия: {{ owner.surname }}</p>
    <p>Имя: {{ owner.first_name }}</p>
    <p>Дата рождения: {{ owner.birth_date|date:"d.m.Y H:i" }}</p>
</body>
</html>
```

6) Создайте файл urls.py в папке приложения, подключите его к главному urls.py проекта через include(). Опишите URL-маршрут, который принимает идентификатор владельца и вызывает представление из задания 4.

В `urls.py` проекта и новосозданном для приложения добавляем код из текста задачи добавляем маршрут к Владельцам (cтранице с ними) и запускаем сервер по запрошенному адресу:

![Результат Практического задания 2.1 4](images/subtask7.png)

## 1.1 Практическое занятие №2.2
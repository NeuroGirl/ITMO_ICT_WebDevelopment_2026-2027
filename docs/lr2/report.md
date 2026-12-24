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

![Результат Практического задания 2.1 6](images/subtask7.png)

## 1.2 Практическое занятие №2.2

1) Правильно настройте связь между автомобилем, владением и владельцем. У владения есть дата начала и дата окончания — используйте промежуточную модель

Подключаем ассоциативную сущность `owners` в модель машины (Car), модель Ownership уже была, также добавляем методы из кода перед задаием, так как раньше их не было

Измененный код смотреть в файле `project_first_app/models.py`

Изменения (новое поле) добавляюся миграцией `0002_car_owners.py`

2) Реализуйте вывод всех владельцев функционально (FBV). Добавьте данные минимум о трёх владельцах. Нужны контроллер (views) и шаблоны (templates)

Список владельцев реализован функциональным представлением `owner_list` в `view.py` и шаблоном `owner_list.html`. 

```
def owner_list(request):
    owners = Owner.objects.order_by("surname", "first_name")
    return render(request, "project_first_app/owner_list.html", {"owners": owners})
```

Демонстрационные данные добавляются миграцией `0003_seed_practice2_data`.

Маршрут: `/owners/`; из списка можно перейти на ранее созданную страницу владельца `/owner/{id}`.

Добавляем неоходимые изменения в `urls.py` приложения:

```
urlpatterns = [
    path("owners/", views.owner_list, name="owner_list"),
]
```

![Результат Практического задания 2.2 2](images/subtask8.png)

Как мы видим, выводятся данные о двух ранее добавленных владельцах (см практическое задание 1 пункт 4) и новых добавленных трех, в сумме 5.

3) Реализуйте вывод всех автомобилей, вывод автомобиля по id и обновление на основе классов (CBV). Добавьте данные минимум о трёх автомобилях. Нужны контроллер (views) и шаблоны (templates)

Список автомобилей, просмотр автомобиля по первичному ключу и редактирование реализованы классовыми представлениями `CarListView`, `CarDetailView` и `CarUpdateView` в `view.py`. 

```
class CarListView(ListView):
    model = Car
    template_name = "project_first_app/car_list.html"
    context_object_name = "cars"
    ordering = ("registration_number",)

class CarDetailView(DetailView):
    model = Car
    template_name = "project_first_app/car_detail.html"
    context_object_name = "car"

class CarUpdateView(UpdateView):
    model = Car
    fields = ("registration_number", "make", "model", "color")
    template_name = "project_first_app/car_form.html"
    success_url = reverse_lazy("car_list")
```

Для них созданы шаблоны `car_list.html`, `car_detail.html` и `car_form.html`. Миграция `0003_seed_practice2_data` добавляет три демонстрационных автомобиля.

Маршруты: `/cars/`, `/cars/<id>/` и `/cars/<id>/update/`.

Добавляем неоходимые изменения в `urls.py` приложения:

```
urlpatterns = [
    path("cars/", views.CarListView.as_view(), name="car_list"),
    path("cars/<int:pk>/", views.CarDetailView.as_view(), name="car_detail"),
    path("cars/<int:pk>/update/", views.CarUpdateView.as_view(), name="car_update"),
]
```

![Результат Практического задания 2.2 3](images/subtask9.png)

Как мы видим, выводятся данные о четырех ранее добавленных владельцах (см практическое задание 1 пункт 4) и новых добавленных трех, в сумме 7.

![Результат Практического задания 2.2 3](images/subtask10.png)

![Результат Практического задания 2.2 3](images/subtask11.png)

Изменим цвет машины с серебристого на красный и убедимся, что он изменился:

![Результат Практического задания 2.2 3](images/subtask12.png)

Проверим терминал:

![Результат Практического задания 2.2 3](images/subtask13.png)

4) Реализуйте форму ввода владельца функционально (FBV). Добавьте минимум ещё трёх владельцев через форму. Нужны форма (Form), контроллер (views) и шаблоны (templates)

Для ввода владельца создан файл `forms.py` и форма `OwnerForm`. 

```
from django import forms
from .models import Car, Owner

class OwnerForm(forms.ModelForm):
    class Meta:
        model = Owner
        fields = ("surname", "first_name", "birth_date")
```

FBV `owner_create` в `views.py` показывает пустую форму при GET, проверяет и сохраняет отправленные данные при POST, затем перенаправляет к списку владельцев. 

```
def owner_create(request):
    if request.method == "POST":
        form = OwnerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("owner_list")
    else:
        form = OwnerForm()
    return render(request, "owner_form.html", {"form": form})
```

Шаблон формы — `owner_form.html`, внесены изменения в шаблон `owner_list.html` - кнопка добавить владельца; список доступен по адресу `/owners/`, форма — `/owners/add/`.

Добавляем неоходимые изменения в `urls.py` приложения:

```
urlpatterns = [
    path("owners/add/", views.owner_create, name="owner_create"),
]
```

Данные добавлены через форму (теперь в сумме их в базе 8):

![Результат Практического задания 2.2 4](images/subtask14.png)
![Результат Практического задания 2.2 4](images/subtask15.png)
![Результат Практического задания 2.2 4](images/subtask16.png)


5) Реализуйте форму создания, обновления и удаления автомобиля на основе классов (CBV). Добавьте минимум ещё три автомобиля. Нужны форма (Form), контроллер (views) и шаблоны (templates)

Для создания и обновления автомобиля создана `CarForm` в файле `forms.py`.

```
class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ("registration_number", "make", "model", "color")
```

Классовые представления `CarCreateView`, `CarUpdateView` и `CarDeleteView` в `views.py` реализуют создание, обновление и подтверждаемое удаление.

```
class CarCreateView(CreateView):
    model = Car
    form_class = CarForm
    template_name = "car_form.html"
    success_url = reverse_lazy("car_list")

class CarUpdateView(UpdateView):
    model = Car
    form_class = CarForm
    template_name = "car_form.html"
    success_url = reverse_lazy("car_list")

class CarDeleteView(DeleteView):
    model = Car
    template_name = "car_confirm_delete.html"
    success_url = reverse_lazy("car_list")
```
 
Шаблоны формы и подтверждения: `car_form.html` и `car_confirm_delete.html`, внесены изменения в шаблон `car_list.html` - кнопка удалить автомобиль. 

Маршруты - список: `/cars/`; добавление: `/cars/add/`; изменение и удаление: `/cars/<id>/update/` и `/cars/<id>/delete/`.

Добавляем неоходимые изменения в `urls.py` приложения:

```
urlpatterns = [
    path("cars/add/", views.CarCreateView.as_view(), name="car_create"),
    path("cars/<int:pk>/delete/", views.CarDeleteView.as_view(), name="car_delete"),
]
```

Данные добавлены через форму (теперь в сумме их в базе 10):

![Результат Практического задания 2.2 5](images/subtask17.png)
![Результат Практического задания 2.2 5](images/subtask18.png)
![Результат Практического задания 2.2 5](images/subtask19.png)
![Результат Практического задания 2.2 5](images/subtask20.png)

## 1.3 Практическое занятие №2.3



## 2. Выполнение основного задания
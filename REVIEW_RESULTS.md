# Результаты проверки домашнего задания по тестированию Django-проекта

**Дата проверки:** 20 октября 2025  
**Проверяемое задание:** Тестирование Django проекта  
**Итоговая оценка:** **1 балл из 8 возможных**  
**Минимальный порог для зачёта:** 6 баллов  

**Статус:** ❌ **Работа не принята. Требуется доработка.**

---

## Оглавление
1. [Краткое резюме](#краткое-резюме)
2. [Критические проблемы](#критические-проблемы)
3. [Детальная оценка по критериям](#детальная-оценка-по-критериям)
4. [Результаты запуска тестов](#результаты-запуска-тестов)
5. [Подробный разбор ошибок](#подробный-разбор-ошибок)
6. [Пошаговый план исправления](#пошаговый-план-исправления)
7. [Примеры корректного кода](#примеры-корректного-кода)

---

## Краткое резюме

Ваш проект содержит базовую структуру тестов, но **критически не соответствует требованиям задания**. Из шести критериев оценивания выполнен лишь один частично (проверка доступности страниц). Отсутствуют тесты контекста, прав доступа, детальной страницы и валидатора. Существующий тест проверки шаблонов содержит **синтаксические ошибки** и не проходит.

---

## Критические проблемы

### 1. Проект не запускается без модификации
**Проблема:**  
При попытке запустить тесты возникает ошибка:
```
ModuleNotFoundError: No module named 'debug_toolbar'
ModuleNotFoundError: No module named 'django_cleanup'
ModuleNotFoundError: No module named 'import_export'
```

**Причина:**  
В файлах `HomeWork/settings.py` и `workers/admin.py` используются зависимости, которые не установлены в окружении.

**Что требуется:**
- Либо установите все зависимости: `pip install django-debug-toolbar django-cleanup django-import-export`
- Либо создайте файл `requirements.txt` с полным списком зависимостей
- Либо удалите/закомментируйте неиспользуемые модули

### 2. Тесты падают с ошибками
**Количество тестов:** 2 найдено  
**Успешных:** 1  
**Падающих:** 1 (с двумя подтестами)

**Статус:**
```
test_static_page ... ✅ OK
test_url_correct_template ... ❌ FAIL (2 failures)
```

### 3. Покрытие требований: 12.5%
Из 8 баллов получен только 1 балл за частичную проверку доступности страниц.

---

## Детальная оценка по критериям

### K1: Тесты доступности и контекста главной страницы (1 балл)
**Получено:** 0 баллов  
**Статус:** ⚠️ Частично выполнено

#### Что сделано правильно:
✅ Проверка HTTP-статуса главной страницы работает:
```python
def test_static_page(self) -> None:
    pages: tuple = ('', '/list/')
    for page in pages:
        response = self.guest_client.get(page)
        self.assertEqual(response.status_code, HTTPStatus.OK)
```

#### Что отсутствует:
❌ **Проверка контекста** — главная страница передаёт данные через переменную `home`, но тест не проверяет:
- Наличие ключа `'home'` в `response.context`
- Тип данных (должен быть `QuerySet` или `ValuesListQuerySet`)
- Структуру данных (кортежи с `(name, skills)`)

**Требуемый код:**
```python
def test_home_page_context(self):
    """Проверка контекста главной страницы"""
    response = self.guest_client.get('')
    
    # Проверяем наличие ключа в контексте
    self.assertIn('home', response.context)
    
    # Проверяем, что данные присутствуют
    home_data = response.context['home']
    self.assertIsNotNone(home_data)
    
    # Если есть данные Person, проверяем структуру
    # (каждый элемент — кортеж из 2 элементов: name, skills)
```

---

### K2: Тесты доступности и контекста списка пользователей (1 балл)
**Получено:** 0 баллов  
**Статус:** ⚠️ Частично выполнено

#### Что сделано правильно:
✅ Проверка доступности `/list/` реализована в `test_static_page`

#### Что отсутствует:
❌ **Проверка контекста** — страница списка передаёт данные через переменную `all`, но тест не проверяет:
- Наличие ключа `'all'` в контексте
- Структуру данных (кортежи из 7 элементов: name, sex, skills, skill_level, description, employment, gallery)
- Корректность передаваемых полей

**Требуемый код:**
```python
def test_list_page_context(self):
    """Проверка контекста страницы списка сотрудников"""
    response = self.guest_client.get('/list/')
    
    # Проверяем наличие ключа
    self.assertIn('all', response.context)
    
    # Проверяем тип данных
    all_data = response.context['all']
    self.assertIsNotNone(all_data)
```

---

### K3: Тесты прав доступа до страницы с подробной информацией (1 балл)
**Получено:** 0 баллов  
**Статус:** ❌ Полностью отсутствует

#### Проблема:
В вашем проекте есть URL `/person/<int:pk>/` с декоратором `@login_required`, но **тесты для этой страницы полностью отсутствуют**.

#### Что требуется проверить:
1. **Неавторизованный пользователь** должен получать редирект на страницу логина
2. **Авторизованный пользователь** должен получать HTTP 200

**Требуемый код:**
```python
from django.contrib.auth.models import User

class TestDetailPageAccess(TestCase):
    def setUp(self):
        # Создаём тестового пользователя
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        # Создаём тестовый объект Person
        self.person = Person.objects.create(
            name='Иван Иванов',
            sex='male',
            skills='fronted',
            skill_level='5',
            employment='2024-01-15'
        )
        self.guest_client = Client()
        self.authorized_client = Client()
        self.authorized_client.login(username='testuser', password='testpass123')
    
    def test_detail_redirect_for_unauthorized(self):
        """Неавторизованный пользователь перенаправляется на логин"""
        response = self.guest_client.get(f'/person/{self.person.pk}/')
        
        # Проверяем редирект на страницу логина
        self.assertRedirects(
            response,
            f'/login/?next=/person/{self.person.pk}/'
        )
    
    def test_detail_accessible_for_authorized(self):
        """Авторизованный пользователь получает доступ"""
        response = self.authorized_client.get(f'/person/{self.person.pk}/')
        self.assertEqual(response.status_code, HTTPStatus.OK)
```

---

### K4: Тесты контекста страницы с подробной информацией (1 балл)
**Получено:** 0 баллов  
**Статус:** ❌ Полностью отсутствует

#### Проблема:
Помимо проверки доступа, необходимо проверить **корректность передаваемых данных** в контексте.

**Требуемый код:**
```python
def test_detail_page_context(self):
    """Проверка контекста детальной страницы"""
    response = self.authorized_client.get(f'/person/{self.person.pk}/')
    
    # Проверяем наличие ключа 'detail' в контексте
    self.assertIn('detail', response.context)
    
    # Проверяем, что передан правильный объект
    detail_obj = response.context['detail']
    self.assertEqual(detail_obj.pk, self.person.pk)
    self.assertEqual(detail_obj.name, 'Иван Иванов')
    self.assertEqual(detail_obj.skills, 'fronted')
```

---

### K5: Тест валидатора (3 балла)
**Получено:** 0 баллов  
**Статус:** ❌ Полностью отсутствует + валидатор некорректен

#### Критическая проблема №1: Тест отсутствует
В файле `workers/tests.py` **нет ни одного теста**, проверяющего работу валидатора модели `Employee`.

#### Критическая проблема №2: Валидатор содержит ошибки
Ваш текущий код валидатора в `workers/models.py`:
```python
class Employee(models.Model):
    desk = models.ForeignKey(Desk, on_delete=models.CASCADE)

    def clean(self):
        neighbors = Employee.objects.filter(
            desk__number__in=[
                self.desk.number - 1,
                self.desk.number + 1
            ]
        )
        for neighbor in neighbors:
            # ❌ ОШИБКА: создаётся кортеж вместо логического выражения
            if (self.skills == 'fronted', 'beckend' and neighbor.skills == 'testing') or \
                    (self.skills == 'testing' and neighbor.skills == 'fronted', 'beckend'):
                raise ValidationError("Нельзя размещать разработчиков и тестировщиков за соседними столами!")
```

#### Выявленные ошибки:

**Ошибка 1:** У модели `Employee` **отсутствует поле `skills`**  
Вы обращаетесь к `self.skills`, но это поле не определено в модели.

**Ошибка 2:** Неправильная логика условия  
Выражение `(self.skills == 'fronted', 'beckend')` создаёт кортеж `('fronted', 'beckend')`, который всегда истинен. Это **не** означает проверку на равенство нескольким значениям.

**Ошибка 3:** Логика не выполняет задуманной проверки  
Текущий код никогда не сработает корректно из-за синтаксических ошибок.

#### Как исправить валидатор:

**Вариант 1: Добавить поле skills в Employee**
```python
class Employee(models.Model):
    desk = models.ForeignKey(Desk, on_delete=models.CASCADE)
    skills = models.CharField(
        'Навыки',
        choices=CHOISE_SKILLS,
        max_length=18
    )

    def clean(self):
        if not self.desk:
            return
            
        neighbors = Employee.objects.filter(
            desk__number__in=[
                self.desk.number - 1,
                self.desk.number + 1
            ]
        ).exclude(pk=self.pk)  # Исключаем себя
        
        for neighbor in neighbors:
            # Разработчик не может сидеть рядом с тестировщиком
            if (self.skills in ('fronted', 'beckend') and neighbor.skills == 'testing') or \
               (self.skills == 'testing' and neighbor.skills in ('fronted', 'beckend')):
                raise ValidationError(
                    "Нельзя размещать разработчиков и тестировщиков за соседними столами!"
                )
```

**Вариант 2: Связать Employee с Person**
```python
class Employee(models.Model):
    desk = models.ForeignKey(Desk, on_delete=models.CASCADE)
    person = models.ForeignKey(Person, on_delete=models.CASCADE)

    def clean(self):
        if not self.desk or not self.person:
            return
            
        neighbors = Employee.objects.filter(
            desk__number__in=[
                self.desk.number - 1,
                self.desk.number + 1
            ]
        ).exclude(pk=self.pk).select_related('person')
        
        for neighbor in neighbors:
            # Используем навыки из связанного Person
            if (self.person.skills in ('fronted', 'beckend') and 
                neighbor.person.skills == 'testing') or \
               (self.person.skills == 'testing' and 
                neighbor.person.skills in ('fronted', 'beckend')):
                raise ValidationError(
                    "Нельзя размещать разработчиков и тестировщиков за соседними столами!"
                )
```

#### Требуемый тест валидатора:
```python
from django.core.exceptions import ValidationError

class TestEmployeeValidator(TestCase):
    def setUp(self):
        # Создаём столы
        self.desk1 = Desk.objects.create(number=1)
        self.desk2 = Desk.objects.create(number=2)
        self.desk3 = Desk.objects.create(number=3)
    
    def test_validator_forbids_developer_next_to_tester(self):
        """Валидатор запрещает размещать разработчика рядом с тестировщиком"""
        # Размещаем разработчика за столом 1
        emp1 = Employee.objects.create(desk=self.desk1, skills='fronted')
        
        # Пытаемся разместить тестировщика за столом 2 (соседний)
        emp2 = Employee(desk=self.desk2, skills='testing')
        
        # Должна возникнуть ошибка валидации
        with self.assertRaises(ValidationError) as context:
            emp2.full_clean()
        
        # Проверяем текст ошибки
        self.assertIn('соседними столами', str(context.exception))
    
    def test_validator_allows_developers_next_to_each_other(self):
        """Валидатор разрешает размещать разработчиков рядом"""
        emp1 = Employee.objects.create(desk=self.desk1, skills='fronted')
        emp2 = Employee(desk=self.desk2, skills='beckend')
        
        # Не должно быть ошибки
        try:
            emp2.full_clean()
            emp2.save()
        except ValidationError:
            self.fail("Валидатор не должен запрещать размещение двух разработчиков рядом")
    
    def test_validator_allows_non_adjacent_desks(self):
        """Валидатор разрешает размещение за несоседними столами"""
        emp1 = Employee.objects.create(desk=self.desk1, skills='fronted')
        emp3 = Employee(desk=self.desk3, skills='testing')
        
        # Столы 1 и 3 не соседние, ошибки быть не должно
        try:
            emp3.full_clean()
            emp3.save()
        except ValidationError:
            self.fail("Валидатор не должен запрещать размещение за несоседними столами")
```

---

### K6: Соответствие PEP8 и Django Coding Style (1 балл)
**Получено:** 0 баллов  
**Статус:** ❌ Множественные нарушения

#### Выявленные нарушения:

**1. В файле `workers/views.py`:**

❌ **Неосмысленные имена переменных:**
```python
# Плохо:
a = {'home': Person.objects.values_list('name', 'skills')}
b = {'all': Person.objects.values_list(...)}
c = {'detail': Person.objects.get(pk=pk)}

# Хорошо:
context = {'home': Person.objects.values_list('name', 'skills')}
context = {'all': Person.objects.values_list(...)}
context = {'detail': Person.objects.get(pk=pk)}
```

❌ **Дублирующиеся импорты:**
```python
# У вас импорт Person встречается 3 раза:
from .models import Person
from django.http import HttpResponse
from django.template.loader import render_to_string
from workers.models import Person  # ← дубль
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .models import Person  # ← ещё один дубль
```

**Правильно:**
```python
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Person
```

❌ **Неиспользуемые импорты:**
- `HttpResponse` — не используется
- `render_to_string` — не используется
- `redirect` — не используется

❌ **Отсутствуют пустые строки между функциями:**
```python
# Плохо:
def home(request):
    ...
def list(request):
    ...

# Хорошо:
def home(request):
    ...


def list(request):
    ...
```

**2. В файле `workers/models.py`:**

❌ **Неиспользуемые импорты:**
```python
from random import choice  # ← не используется
from symtable import Class  # ← не используется
```

**3. В файле `workers/admin.py`:**

❌ **Неиспользуемые импорты:**
```python
from tkinter import Image  # ← не используется
```

**4. В файле `workers/tests.py`:**

❌ **Ошибка итерации по словарю:**
```python
# Ваш код (неправильно):
for adress in templates_url.items():  # Возвращает ('', 'HomeWork/index.html/')
    response = self.guest_client.get(adress)  # ← Передаётся кортеж!

# Правильно:
for url, template in templates_url.items():
    response = self.guest_client.get(url)
```

❌ **Лишние слэши в именах шаблонов:**
```python
# Плохо:
'HomeWork/index.html/'

# Хорошо:
'HomeWork/index.html'
```

❌ **Неправильное использование assertTemplateUsed:**
```python
# Плохо:
self.assertTemplateUsed(response, templates_url, error_name)  # ← Словарь вместо строки!

# Хорошо:
self.assertTemplateUsed(response, template)
```

#### Как исправить:
1. Удалите все неиспользуемые импорты
2. Переименуйте переменные `a`, `b`, `c` в осмысленные имена
3. Добавьте пустые строки между определениями функций
4. Примените автоформатирование:
```bash
pip install black isort
black workers/
isort workers/
```

---

## Результаты запуска тестов

### Вывод терминала:
```
PS Q:\WORK\PYT\HomeWork\dz5> python manage.py test -v 2

Found 2 test(s).
Creating test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
...
System check identified no issues (0 silenced).

test_static_page (workers.tests.TestStaticRoutes.test_static_page) ... ok

test_url_correct_template (workers.tests.TestStaticRoutes.test_url_correct_template) ...
  test_url_correct_template (adress=('', 'HomeWork/index.html/')) ... FAIL
  test_url_correct_template (adress=('/list/', 'HomeWork/personal.html/')) ... FAIL

======================================================================
FAIL: test_url_correct_template (workers.tests.TestStaticRoutes.test_url_correct_template) 
      (adress=('', 'HomeWork/index.html/'))
----------------------------------------------------------------------
AssertionError: Ошибка ('', 'HomeWork/index.html/') ожидал шаблон{'': 'HomeWork/index.html/', 
'/list/': 'HomeWork/personal.html/'}: No templates used to render the response

======================================================================
FAIL: test_url_correct_template (workers.tests.TestStaticRoutes.test_url_correct_template) 
      (adress=('/list/', 'HomeWork/personal.html/'))
----------------------------------------------------------------------
AssertionError: Ошибка ('/list/', 'HomeWork/personal.html/') ожидал шаблон{'': 'HomeWork/index.html/', 
'/list/': 'HomeWork/personal.html/'}: No templates used to render the response

----------------------------------------------------------------------
Ran 2 tests in 0.023s

FAILED (failures=2)
```

### Анализ падений:
**Причина:** В строке `for adress in templates_url.items()` метод `.items()` возвращает пары `(ключ, значение)` в виде кортежей. Затем этот кортеж целиком передаётся в `self.guest_client.get(adress)`, что приводит к ошибке, так как `get()` ожидает строку URL, а получает кортеж.

---

## Подробный разбор ошибок

### Ошибка 1: Неправильная итерация по словарю

**Ваш код:**
```python
templates_url: dict = {
    '' : 'HomeWork/index.html/',
    '/list/' : 'HomeWork/personal.html/',
}
for adress in templates_url.items():  # ← items() возвращает кортеж (url, template)
    with self.subTest(adress=adress):
        response = self.guest_client.get(adress)  # ← Ошибка: передаётся кортеж!
```

**Что происходит:**
- `templates_url.items()` возвращает `[('', 'HomeWork/index.html/'), ('/list/', 'HomeWork/personal.html/')]`
- На каждой итерации `adress` становится кортежем, например `('', 'HomeWork/index.html/')`
- `self.guest_client.get(('', 'HomeWork/index.html/'))` — передача кортежа вместо строки URL

**Исправление:**
```python
for url, template in templates_url.items():
    with self.subTest(url=url):
        response = self.guest_client.get(url)
        self.assertTemplateUsed(response, template.rstrip('/'))
```

### Ошибка 2: Передача словаря вместо строки шаблона

**Ваш код:**
```python
self.assertTemplateUsed(response, templates_url, error_name)
#                                  ^^^^^^^^^^^^^ словарь!
```

**Что требуется:**
```python
self.assertTemplateUsed(response, template)
#                                  ^^^^^^^^ строка с именем шаблона
```

### Ошибка 3: Лишние слэши в именах шаблонов

**Ваш код:**
```python
'HomeWork/index.html/'   # ← слэш в конце
'HomeWork/personal.html/'  # ← слэш в конце
```

**Правильно:**
```python
'HomeWork/index.html'
'HomeWork/personal.html'
```

---

## Пошаговый план исправления

### Шаг 1: Настройка окружения
```bash
# Установите недостающие зависимости
pip install django-debug-toolbar django-cleanup django-import-export

# Или создайте requirements.txt
pip freeze > requirements.txt

# Или закомментируйте неиспользуемые модули в settings.py
```

### Шаг 2: Исправление существующего теста
Откройте `workers/tests.py` и исправьте `test_url_correct_template`:

```python
def test_url_correct_template(self) -> None:
    templates_url: dict = {
        '': 'HomeWork/index.html',  # Убрали слэш
        '/list/': 'HomeWork/personal.html',  # Убрали слэш
    }
    for url, template in templates_url.items():  # Распаковываем кортеж
        with self.subTest(url=url):
            response = self.guest_client.get(url)
            error_name: str = f'Ошибка: адрес {url} должен использовать шаблон {template}'
            self.assertTemplateUsed(response, template, error_name)
```

### Шаг 3: Добавление тестов контекста (K1, K2)
Добавьте в класс `TestStaticRoutes`:

```python
def test_home_page_context(self) -> None:
    """Проверка контекста главной страницы"""
    response = self.guest_client.get('')
    self.assertIn('home', response.context, 'В контексте должен быть ключ "home"')
    # Дополнительно можно проверить тип данных
    self.assertIsNotNone(response.context['home'])

def test_list_page_context(self) -> None:
    """Проверка контекста страницы списка"""
    response = self.guest_client.get('/list/')
    self.assertIn('all', response.context, 'В контексте должен быть ключ "all"')
    self.assertIsNotNone(response.context['all'])
```

### Шаг 4: Добавление тестов для detail (K3, K4)
Создайте новый тестовый класс в `workers/tests.py`:

```python
from django.contrib.auth.models import User
from .models import Person


class TestDetailPage(TestCase):
    def setUp(self) -> None:
        # Создаём пользователя для авторизации
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Создаём тестовый объект Person
        self.person = Person.objects.create(
            name='Иван Тестовый',
            sex='male',
            skills='fronted',
            skill_level='5',
            employment='2024-01-15'
        )
        
        # Клиенты
        self.guest_client = Client()
        self.authorized_client = Client()
        self.authorized_client.login(username='testuser', password='testpass123')
    
    def test_detail_redirect_unauthorized(self) -> None:
        """Неавторизованный пользователь перенаправляется на страницу логина"""
        response = self.guest_client.get(f'/person/{self.person.pk}/')
        self.assertRedirects(
            response,
            f'/login/?next=/person/{self.person.pk}/',
            msg_prefix='Должен быть редирект на страницу логина'
        )
    
    def test_detail_accessible_authorized(self) -> None:
        """Авторизованный пользователь получает доступ к странице"""
        response = self.authorized_client.get(f'/person/{self.person.pk}/')
        self.assertEqual(
            response.status_code,
            HTTPStatus.OK,
            'Авторизованный пользователь должен получить статус 200'
        )
    
    def test_detail_page_context(self) -> None:
        """Проверка контекста детальной страницы"""
        response = self.authorized_client.get(f'/person/{self.person.pk}/')
        
        # Проверяем наличие ключа
        self.assertIn('detail', response.context, 'В контексте должен быть ключ "detail"')
        
        # Проверяем корректность объекта
        detail_obj = response.context['detail']
        self.assertEqual(detail_obj.pk, self.person.pk)
        self.assertEqual(detail_obj.name, 'Иван Тестовый')
        self.assertEqual(detail_obj.skills, 'fronted')
    
    def test_detail_uses_correct_template(self) -> None:
        """Проверка использования правильного шаблона"""
        response = self.authorized_client.get(f'/person/{self.person.pk}/')
        self.assertTemplateUsed(response, 'HomeWork/detail.html')
```

### Шаг 5: Исправление и тестирование валидатора (K5)

**5.1. Исправьте модель `Employee` в `workers/models.py`:**

```python
class Employee(models.Model):
    desk = models.ForeignKey(Desk, on_delete=models.CASCADE)
    skills = models.CharField(
        'Навыки',
        choices=CHOISE_SKILLS,
        max_length=18,
        null=True
    )

    def clean(self):
        if not self.desk:
            return
        
        # Исключаем себя из проверки и получаем соседей
        neighbors = Employee.objects.filter(
            desk__number__in=[
                self.desk.number - 1,
                self.desk.number + 1
            ]
        ).exclude(pk=self.pk)
        
        for neighbor in neighbors:
            # Проверяем запрет на размещение разработчиков рядом с тестировщиками
            developer_skills = ('fronted', 'beckend')
            
            if (self.skills in developer_skills and neighbor.skills == 'testing') or \
               (self.skills == 'testing' and neighbor.skills in developer_skills):
                raise ValidationError(
                    "Нельзя размещать разработчиков и тестировщиков за соседними столами!"
                )
```

**5.2. Создайте миграцию:**
```bash
python manage.py makemigrations
python manage.py migrate
```

**5.3. Создайте тест валидатора в `workers/tests.py`:**

```python
from django.core.exceptions import ValidationError
from .models import Desk, Employee


class TestEmployeeValidator(TestCase):
    def setUp(self) -> None:
        # Создаём столы для тестирования
        self.desk1 = Desk.objects.create(number=1)
        self.desk2 = Desk.objects.create(number=2)
        self.desk3 = Desk.objects.create(number=3)
        self.desk10 = Desk.objects.create(number=10)
    
    def test_validator_forbids_developer_near_tester(self) -> None:
        """Валидатор запрещает размещение разработчика рядом с тестировщиком"""
        # Размещаем разработчика за столом 1
        Employee.objects.create(desk=self.desk1, skills='fronted')
        
        # Пытаемся разместить тестировщика за соседним столом 2
        emp_tester = Employee(desk=self.desk2, skills='testing')
        
        # Ожидаем ValidationError
        with self.assertRaises(ValidationError) as context:
            emp_tester.full_clean()
        
        # Проверяем сообщение об ошибке
        self.assertIn('соседними столами', str(context.exception))
    
    def test_validator_forbids_tester_near_developer(self) -> None:
        """Валидатор запрещает размещение тестировщика рядом с разработчиком"""
        # Размещаем тестировщика за столом 1
        Employee.objects.create(desk=self.desk1, skills='testing')
        
        # Пытаемся разместить разработчика за соседним столом 2
        emp_dev = Employee(desk=self.desk2, skills='beckend')
        
        with self.assertRaises(ValidationError):
            emp_dev.full_clean()
    
    def test_validator_allows_developers_together(self) -> None:
        """Валидатор разрешает размещение двух разработчиков рядом"""
        Employee.objects.create(desk=self.desk1, skills='fronted')
        emp2 = Employee(desk=self.desk2, skills='beckend')
        
        # Не должно быть ValidationError
        try:
            emp2.full_clean()
            emp2.save()
        except ValidationError:
            self.fail("Валидатор не должен запрещать размещение разработчиков рядом")
    
    def test_validator_allows_testers_together(self) -> None:
        """Валидатор разрешает размещение двух тестировщиков рядом"""
        Employee.objects.create(desk=self.desk1, skills='testing')
        emp2 = Employee(desk=self.desk2, skills='testing')
        
        try:
            emp2.full_clean()
            emp2.save()
        except ValidationError:
            self.fail("Валидатор не должен запрещать размещение тестировщиков рядом")
    
    def test_validator_allows_non_adjacent_desks(self) -> None:
        """Валидатор разрешает размещение за несоседними столами"""
        Employee.objects.create(desk=self.desk1, skills='fronted')
        emp_far = Employee(desk=self.desk10, skills='testing')
        
        # Столы 1 и 10 не соседние
        try:
            emp_far.full_clean()
            emp_far.save()
        except ValidationError:
            self.fail("Валидатор не должен срабатывать для несоседних столов")
```

### Шаг 6: Наведение порядка в коде (K6)

**6.1. Исправьте `workers/views.py`:**

```python
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Person


def home(request):
    """Главная страница со списком сотрудников"""
    template_name = 'HomeWork/index.html'
    context = {
        'home': Person.objects.values_list('name', 'skills')
    }
    return render(request, template_name, context)


def list(request):
    """Страница со списком всех сотрудников"""
    template_name = 'HomeWork/personal.html'
    context = {
        'all': Person.objects.values_list(
            'name', 'sex', 'skills', 'skill_level',
            'description', 'employment', 'gallery'
        )
    }
    return render(request, template_name, context)


@login_required
def detail(request, pk):
    """Детальная страница сотрудника"""
    template_name = 'HomeWork/detail.html'
    context = {
        'detail': Person.objects.get(pk=pk)
    }
    return render(request, template_name, context)
```

**6.2. Исправьте `workers/models.py`:**

Удалите неиспользуемые импорты:
```python
# Удалите эти строки:
from random import choice
from symtable import Class
```

**6.3. Исправьте `workers/admin.py`:**

Удалите неиспользуемые импорты:
```python
# Удалите эту строку:
from tkinter import Image
```

**6.4. Примените автоформатирование:**

```bash
# Установите инструменты
pip install black isort flake8

# Примените форматирование
black workers/
isort workers/

# Проверьте соответствие PEP8
flake8 workers/ --exclude=migrations
```

### Шаг 7: Финальная проверка

```bash
# Запустите все тесты
python manage.py test -v 2

# Убедитесь, что все тесты проходят
# Ожидаемый результат: 10+ тестов, все OK
```

---

## Примеры корректного кода

### Полный файл `workers/tests.py` (итоговый вариант)

```python
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.test import Client, TestCase
from http import HTTPStatus

from .models import Desk, Employee, Person


class TestStaticRoutes(TestCase):
    """Тесты маршрутов без авторизации"""
    
    def setUp(self) -> None:
        self.guest_client = Client()
    
    def test_static_page(self) -> None:
        """Проверка доступности главной страницы и списка"""
        pages: tuple = ('', '/list/')
        for page in pages:
            with self.subTest(page=page):
                response = self.guest_client.get(page)
                error_name: str = f'Ошибка доступа к странице {page}'
                self.assertEqual(response.status_code, HTTPStatus.OK, error_name)
    
    def test_url_correct_template(self) -> None:
        """Проверка использования правильных шаблонов"""
        templates_url: dict = {
            '': 'HomeWork/index.html',
            '/list/': 'HomeWork/personal.html',
        }
        for url, template in templates_url.items():
            with self.subTest(url=url):
                response = self.guest_client.get(url)
                error_name: str = f'Адрес {url} должен использовать шаблон {template}'
                self.assertTemplateUsed(response, template, error_name)
    
    def test_home_page_context(self) -> None:
        """Проверка контекста главной страницы"""
        response = self.guest_client.get('')
        self.assertIn('home', response.context, 'В контексте должен быть ключ "home"')
        self.assertIsNotNone(response.context['home'])
    
    def test_list_page_context(self) -> None:
        """Проверка контекста страницы списка"""
        response = self.guest_client.get('/list/')
        self.assertIn('all', response.context, 'В контексте должен быть ключ "all"')
        self.assertIsNotNone(response.context['all'])


class TestDetailPage(TestCase):
    """Тесты страницы с детальной информацией о сотруднике"""
    
    def setUp(self) -> None:
        # Создаём пользователя для авторизации
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Создаём тестовый объект Person
        self.person = Person.objects.create(
            name='Иван Тестовый',
            sex='male',
            skills='fronted',
            skill_level='5',
            employment='2024-01-15'
        )
        
        # Клиенты
        self.guest_client = Client()
        self.authorized_client = Client()
        self.authorized_client.login(username='testuser', password='testpass123')
    
    def test_detail_redirect_unauthorized(self) -> None:
        """Неавторизованный пользователь перенаправляется на страницу логина"""
        response = self.guest_client.get(f'/person/{self.person.pk}/')
        self.assertRedirects(
            response,
            f'/login/?next=/person/{self.person.pk}/',
            msg_prefix='Должен быть редирект на страницу логина'
        )
    
    def test_detail_accessible_authorized(self) -> None:
        """Авторизованный пользователь получает доступ к странице"""
        response = self.authorized_client.get(f'/person/{self.person.pk}/')
        self.assertEqual(
            response.status_code,
            HTTPStatus.OK,
            'Авторизованный пользователь должен получить статус 200'
        )
    
    def test_detail_page_context(self) -> None:
        """Проверка контекста детальной страницы"""
        response = self.authorized_client.get(f'/person/{self.person.pk}/')
        
        # Проверяем наличие ключа
        self.assertIn('detail', response.context, 'В контексте должен быть ключ "detail"')
        
        # Проверяем корректность объекта
        detail_obj = response.context['detail']
        self.assertEqual(detail_obj.pk, self.person.pk)
        self.assertEqual(detail_obj.name, 'Иван Тестовый')
        self.assertEqual(detail_obj.skills, 'fronted')
    
    def test_detail_uses_correct_template(self) -> None:
        """Проверка использования правильного шаблона"""
        response = self.authorized_client.get(f'/person/{self.person.pk}/')
        self.assertTemplateUsed(response, 'HomeWork/detail.html')


class TestEmployeeValidator(TestCase):
    """Тесты валидатора модели Employee"""
    
    def setUp(self) -> None:
        # Создаём столы для тестирования
        self.desk1 = Desk.objects.create(number=1)
        self.desk2 = Desk.objects.create(number=2)
        self.desk3 = Desk.objects.create(number=3)
        self.desk10 = Desk.objects.create(number=10)
    
    def test_validator_forbids_developer_near_tester(self) -> None:
        """Валидатор запрещает размещение разработчика рядом с тестировщиком"""
        # Размещаем разработчика за столом 1
        Employee.objects.create(desk=self.desk1, skills='fronted')
        
        # Пытаемся разместить тестировщика за соседним столом 2
        emp_tester = Employee(desk=self.desk2, skills='testing')
        
        # Ожидаем ValidationError
        with self.assertRaises(ValidationError) as context:
            emp_tester.full_clean()
        
        # Проверяем сообщение об ошибке
        self.assertIn('соседними столами', str(context.exception))
    
    def test_validator_forbids_tester_near_developer(self) -> None:
        """Валидатор запрещает размещение тестировщика рядом с разработчиком"""
        # Размещаем тестировщика за столом 1
        Employee.objects.create(desk=self.desk1, skills='testing')
        
        # Пытаемся разместить разработчика за соседним столом 2
        emp_dev = Employee(desk=self.desk2, skills='beckend')
        
        with self.assertRaises(ValidationError):
            emp_dev.full_clean()
    
    def test_validator_allows_developers_together(self) -> None:
        """Валидатор разрешает размещение двух разработчиков рядом"""
        Employee.objects.create(desk=self.desk1, skills='fronted')
        emp2 = Employee(desk=self.desk2, skills='beckend')
        
        # Не должно быть ValidationError
        try:
            emp2.full_clean()
            emp2.save()
        except ValidationError:
            self.fail("Валидатор не должен запрещать размещение разработчиков рядом")
    
    def test_validator_allows_testers_together(self) -> None:
        """Валидатор разрешает размещение двух тестировщиков рядом"""
        Employee.objects.create(desk=self.desk1, skills='testing')
        emp2 = Employee(desk=self.desk2, skills='testing')
        
        try:
            emp2.full_clean()
            emp2.save()
        except ValidationError:
            self.fail("Валидатор не должен запрещать размещение тестировщиков рядом")
    
    def test_validator_allows_non_adjacent_desks(self) -> None:
        """Валидатор разрешает размещение за несоседними столами"""
        Employee.objects.create(desk=self.desk1, skills='fronted')
        emp_far = Employee(desk=self.desk10, skills='testing')
        
        # Столы 1 и 10 не соседние
        try:
            emp_far.full_clean()
            emp_far.save()
        except ValidationError:
            self.fail("Валидатор не должен срабатывать для несоседних столов")
```

---

## Итоговая таблица оценивания

| Критерий | Макс. баллов | Получено | Комментарий |
|----------|--------------|----------|-------------|
| K1: Тесты главной страницы | 1 | 0 | Доступность проверена, контекст не проверен |
| K2: Тесты списка пользователей | 1 | 0 | Доступность проверена, контекст не проверен |
| K3: Тесты прав доступа detail | 1 | 0 | Полностью отсутствует |
| K4: Тесты контекста detail | 1 | 0 | Полностью отсутствует |
| K5: Тест валидатора | 3 | 0 | Отсутствует + валидатор некорректен |
| K6: PEP8 и Django style | 1 | 0 | Множественные нарушения |
| **ИТОГО** | **8** | **1** | **Требуется доработка** |

**Минимум для зачёта:** 6 баллов  
**Текущий результат:** 1 балл (12.5%)

---

## Заключение

Ваша работа демонстрирует **начальное понимание** структуры Django-тестов, но не соответствует требованиям задания. Для успешной сдачи необходимо:

1. ✅ **Исправить падающий тест** `test_url_correct_template`
2. ✅ **Добавить проверки контекста** для главной страницы и списка
3. ✅ **Реализовать тесты для detail** (доступ + контекст)
4. ✅ **Исправить валидатор** и написать для него тесты
5. ✅ **Навести порядок в коде** согласно PEP8

Следуйте пошаговому плану исправления, приведённому выше. После доработки запустите тесты командой `python manage.py test -v 2` — все тесты должны пройти успешно.

При возникновении вопросов обращайтесь к примерам корректного кода в этом документе.

**Удачи в доработке!** 🚀

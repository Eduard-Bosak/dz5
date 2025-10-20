from random import choice
from symtable import Class
from django.core.exceptions import ValidationError
from django.db import models

CHOISE_SEX = [('male', 'Муж'), ('female', 'Жен')]
CHOISE_SKILLS = [('fronted', 'фронтенд'), ('beckend','бэкенд'), ('testing', 'тестирование'), ('project management', 'управление проектами')]
CHOISE_SKILL_LEVEL = [('1', '1'), ('2', '2'), ('3', '3'), ('4', '4'), ('5', '5'),('6', '6'), ('7', '7'), ('8', '8'), ('9', '9'), ('10', '10')]

class Person(models.Model):
    name = models.CharField('ФИО (при наличии)', max_length=200, null=True)
    sex = models.CharField('Пол', choices=CHOISE_SEX, null=True, max_length=6)
    skills = models.CharField('Навыки', choices=CHOISE_SKILLS, null=True, max_length=18)
    skill_level = models.CharField('Уровень освоения навыка', choices=CHOISE_SKILL_LEVEL, max_length=20, null=True)
    description = models.CharField('Описание', max_length=500, blank=True, null=True)
    is_on_main = models.BooleanField(default=False)
    employment = models.DateField('Дата трудоустройства', auto_now=False, auto_now_add=False, null=True)
    gallery = models.ImageField(upload_to='images',null=True, blank=True)

    class Meta:
        ordering = ['employment']
        verbose_name = 'IT-специалисты'
        verbose_name_plural = 'IT-специалисты'

    def __str__(self):
        return self.name

class Desk(models.Model):
    number = models.IntegerField(unique=True)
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
            if (self.skills == 'fronted', 'beckend' and neighbor.skills == 'testing') or \
                    (self.skills == 'testing' and neighbor.skills == 'fronted', 'beckend'):
                raise ValidationError("Нельзя размещать разработчиков и тестировщиков за соседними столами!")






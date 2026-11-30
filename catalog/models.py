from django.db import models
from django.urls import reverse

class MyModel(models.Model):
    """Типичный класс модели, производный от класса Model."""

    my_field_name = models.CharField(max_length=20, help_text= 'Введите описание поля')

    class Meta:
        ordering = ['-my_field_name',]

    def get_absolute_url(self):
        """Возвращает URl-адрес для доступа к определенному эклемпляру MyModelName."""
        return reverse('my-detail-view', args=[str(self.id)])

    def __str__(self):
        """Строка для представления объекта MyModelName (например, в административной панели и т.д.)."""
        return self.my_field_name


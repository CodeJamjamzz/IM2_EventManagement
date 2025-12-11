from django.contrib import admin
from .models import Account
from .models import Student
from .models import Teacher

# Register your models here.
admin.site.register(Account)
admin.site.register(Student)
admin.site.register(Teacher)

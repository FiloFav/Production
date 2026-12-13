from django.contrib import admin
from .models import Department, Part, Machine, Capability, Batch


# Register your models here.
admin.site.register([Department, Part, Machine, Capability, Batch])

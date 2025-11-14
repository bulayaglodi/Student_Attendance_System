from django.db import models

# Create your models here.

class studentAttendance(models.Model) :
    name = models.CharField()
    student_id = models.CharField()
    is_present = models.BooleanField(default=False)
    date = models.DateField(auto_now_add=True)



from django.db import models
class Course(models.Model):
    course_name=models.CharField(max_length=10)
    duration=models.CharField(max_length=50)
    def __str__(self):
        return self.course_name
class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    roll_no=models.IntegerField()
    email=models.EmailField()
    phone=models.IntegerField()
    address=models.CharField(max_length=100)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)



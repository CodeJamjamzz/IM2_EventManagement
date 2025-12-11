from django.db import models
from User.models import Teacher, Student
# from AttendEvent.models import AttendEvent

# Create your models here.
class Room(models.Model):
    roomID = models.CharField(max_length=50,primary_key=True)
    roomName = models.CharField(max_length=50)

class Event(models.Model):
    roomID = models.ForeignKey(Room, on_delete=models.CASCADE)
    teacher = models.ManyToManyField(Teacher)
    student = models.ManyToManyField(Student, through="AttendEvent")

    eventID = models.CharField(max_length=15, primary_key=True)
    eventTitle = models.CharField(max_length=15)
    dateOfEvent = models.DateTimeField()
    maxParticipants = models.IntegerField(default=20)

class AttendEvent(models.Model):
    studentID = models.ForeignKey(Student,on_delete=models.RESTRICT)
    eventID = models.ForeignKey(Event,on_delete=models.RESTRICT)
    status = models.BooleanField(default=False)
    dateRegistered = models.DateTimeField()



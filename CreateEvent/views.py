from datetime import date

from django.db import connection
from django.shortcuts import render, redirect
from django.views import View

from CreateEvent.models import Event, AttendEvent
from User.models import Student


# Create your views here.
class Display_Events(View):
    template = 'displayEvent.html'

    def get(self, request):
        username = request.session.get('username')
        if not username:
            return redirect('User:login')

        try:
            student = Student.objects.get(username=username)
        except Student.DoesNotExist:
            return redirect('User:login')

        joined_events = AttendEvent.objects.filter(studentID=student).values_list('eventID_id', flat=True)
        available_events = Event.objects.exclude(eventID__in=joined_events)
        return render(request, self.template, {'events': available_events})

class AttendEventView(View):
    template = 'attend_event.html'

    def get(self, request, event_id):
        event = Event.objects.get(pk=event_id)
        context = {'event': event}
        return render(request, self.template, context)

    def post(self, request, event_id):
        student_id = request.session['username']

        try:
            with connection.cursor() as cursor:
                cursor.callproc('register_student_event', [student_id, event_id])
                connection.commit()
                print("working...")
        except Exception as e:
            print("not working...")
            return render(request, self.template, {
                'event': Event.objects.get(pk=event_id),
                'error': str(e)
            })

        return redirect('CreateEvent:display_available_events')

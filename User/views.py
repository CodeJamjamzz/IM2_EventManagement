from django.shortcuts import render, redirect
from django.views import View
from User.models import Account


class IndexView(View):
    def get(self, request):
        return render(request, 'index.html')


class LoginView(View):
    template = "login.html"

    def get(self, request):
        return render(request, self.template)

    def post(self, request):
        username = request.POST.get("username")
        password = request.POST.get("password")
        print("FORM INPUT:", username, password)  # debug

        if Account.objects.filter(username=username, password=password).exists():
            request.session['username'] = username
            print("FOUND IN DB, SESSION SET:", request.session['username'])
            return redirect('CreateEvent:display_available_events')
        else:
            print("NOT FOUND")
            return render(request, self.template, {'error': 'Invalid username or password'})

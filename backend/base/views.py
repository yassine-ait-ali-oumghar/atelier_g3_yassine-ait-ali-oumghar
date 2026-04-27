from django.shortcuts import render
from django.views import View

# Atelier 2 - Pilier 1 : HomeView
class HomeView(View):
    def get(self, request):
        return render(request, 'base/home.html', {})

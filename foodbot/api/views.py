from django.shortcuts import render
from django.http import JsonResponse
from .models import Restaurant
import re

def index(request):
    return render(request, "index.html")

def extract_budget(text):
    match = re.search(r'\d+', text)
    return int(match.group()) if match else None

def search(request):
    query = request.GET.get('q', '')
    budget = extract_budget(query.lower())

    qs = Restaurant.objects.all()

    if budget:
        qs = qs.filter(price__lte=budget)

    qs = qs.order_by('-rating')[:5]

    results = []
    for r in qs:
        results.append(f"{r.name} - ₹{r.price} (⭐ {r.rating})")

    return JsonResponse({"results": results})


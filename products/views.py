from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

def korean_food(request):
    if request.method == 'GET':
        return HttpResponse("1. Kimchi \n 2. Bibimbap \n 3. Tteokbokki \n 4. Bulgogi/Galbi \n 5. Korean Fried Chicken (Dakgangjeong) \n")

def time(request):
    if request.method == 'GET':
        now = datetime.now()
        return HttpResponse(f"Time : {now}")

def me(request):
    if request.method == 'GET':
        return HttpResponse("<img src='https://img.freepik.com/premium-vector/vector-illustration-programmer-flat-design-style_844724-3931.jpg?semt=ais_hybrid&w=740&q=80'> <p> My name is Elnura. I am 20 years old and live in Bishkek. My hobbies are playing guitar, drawing and reading books. </p>")


# Create your views here.

from django.shortcuts import render, redirect
from .models import Crop, Farmer, Query
from .forms import FarmerRegisterForm, QueryForm

def query_page(request):
    form = QueryForm()
    answer = ""

    if request.method == "POST":
        form = QueryForm(request.POST)
        if form.is_valid():
            farmer_id = request.session.get('farmer_id')
            if not farmer_id:
                return redirect('login')
            query = form.save(commit=False)
            query.farmer_id = farmer_id
            query.save()
            question = form.cleaned_data.get("question")
            answer = get_ai_answer(question)

    return render(request, 'agriculture/query.html', {'form': form, 'answer': answer})

def get_ai_answer(question):
    question = question.lower()

    if "rice" in question:
        return "Rice grows best in rainy season with proper irrigation."

    elif "fertilizer" in question:
        return "Use nitrogen fertilizer like urea for better crop growth."

    elif "pest" in question:
        return "Use neem oil or recommended pesticide to control pests."

    else:
        return "Please consult your local agriculture officer for better advice."


# Home Page
def home(request):
    crops = Crop.objects.all()
    return render(request, 'agriculture/home.html', {'crops': crops})


# Farmer Register
def register(request):
    form = FarmerRegisterForm()
    if request.method == "POST":
        form = FarmerRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    return render(request, 'agriculture/register.html', {'form': form})


# Farmer Login
def login_view(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        farmer = Farmer.objects.filter(email=email, password=password).first()
        if farmer:
            request.session['farmer_id'] = farmer.id
            return redirect('dashboard')
    return render(request, 'agriculture/login.html')


# Farmer Dashboard
def dashboard(request):
    crops = Crop.objects.all()
    return render(request, 'agriculture/dashboard.html', {'crops': crops})


# Crop Advisory Page
def crop_advisory(request):
    crops = Crop.objects.all()
    return render(request, 'agriculture/crop_advisory.html', {'crops': crops})
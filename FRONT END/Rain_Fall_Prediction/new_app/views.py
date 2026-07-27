from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render

from .models import predict, x

MODEL_LABELS = {
    "log": "Logistic Regression",
    "dt": "Decision Tree",
    "rf": "Random Forest",
}


def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect("home")

    return render(request, "login.html", {"form": form})


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form = UserCreationForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully.")
            return redirect("home")
        messages.error(request, "Please correct the errors below.")

    return render(request, "signup.html", {"form": form})


@login_required(login_url="login")
def logout_view(request):
    logout(request)
    return redirect("login")


@login_required(login_url="login")
def home(request):
    return render(request, "index.html")


@login_required(login_url="login")
def output(request):
    if request.method != "POST":
        return redirect("home")

    algo = request.POST.get("algo", "rf")
    try:
        row = int(request.POST.get("row", "0"))
    except ValueError:
        row = 0

    out = predict(algo, row)
    rain_probability = float(out[1]) * 100
    no_rain_probability = float(out[0]) * 100

    if rain_probability >= 50:
        class_name = "Yes, it will likely rain tomorrow."
        risk_level = "High"
    elif rain_probability >= 30:
        class_name = "Rain is possible tomorrow."
        risk_level = "Medium"
    else:
        class_name = "No, it is less likely to rain tomorrow."
        risk_level = "Low"

    safe_row = max(0, min(row, len(x) - 1))

    context = {
        "out": class_name,
        "risk_level": risk_level,
        "rain_probability": f"{rain_probability:.2f}",
        "no_rain_probability": f"{no_rain_probability:.2f}",
        "algo_label": MODEL_LABELS.get(algo, "Unknown Model"),
        "row": safe_row,
    }
    return render(request, "output.html", context)
from django.shortcuts import render
from .forms import LoginForm

def login_page(request):
    success_email = None

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            success_email = form.cleaned_data["email"]
            form = LoginForm()  # Reset form after success
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form, "success_email": success_email})

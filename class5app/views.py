from django.shortcuts import render

def login_view(request):
    errors = {}
    success_message = ""

    if request.method == "POST":
        email = request.POST.get("email", "")
        password = request.POST.get("password", "")

        
        if not email:
            errors["email"] = "Email is required"
        elif "@gmail.com" in email:
            errors["email"] = "Gmail email is not allowed"
        elif "@" not in email:
            errors["email"] = "Enter a valid email"

        
        if not password:
            errors["password"] = "Password is required"
        elif len(password) < 6:
            errors["password"] = "Password must be at least 6 characters"

        
        if not errors:
            success_message = f"Thanks for logging in, {email}"

    return render(request, "login.html", {
        "errors": errors,
        "success_message": success_message
    })

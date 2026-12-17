from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Profile, Skill, Project, Education, Experience, SocialLink, ContactMessage

def home(request):
    context = {
        "profile": Profile.objects.filter(is_active=True).first(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.filter(published=True),
        "education": Education.objects.all(),
        "experiences": Experience.objects.all(),
        "social_links": SocialLink.objects.all(),
    }
    return render(request, "portfolio/home.html", context)

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()
        if name and email and message:
            ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
            messages.success(request, "Thanks for reaching out. Your message has been sent.")
        else:
            messages.error(request, "Please complete your name, email and message.")
    return redirect("home")

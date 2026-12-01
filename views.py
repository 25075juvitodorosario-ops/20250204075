from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactForm
from .models import Education, Experience, Profile, Project, Skill


def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Honeypot: se kampu 'website' iha konteúdu, ne'e robot. Ignora kuak-kuak.
            if not form.cleaned_data.get("website"):
                form.save()
            messages.success(request, "Mensajen haruka ho susesu. Obrigadu!")
            return redirect(reverse("home") + "#contact")
        messages.error(request, "Mensajen la haruka. Haree fali kampu sira ne'ebé iha sala.")
    else:
        form = ContactForm()

    context = {
        "profile": Profile.objects.first(),
        "educations": Education.objects.all(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.all(),
        "experiences": Experience.objects.all(),
        "form": form,
    }
    return render(request, "index.html", context)

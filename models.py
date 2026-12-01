from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Profile(models.Model):
    full_name = models.CharField("Naran kompletu", max_length=120)
    title = models.CharField("Títulu / profisaun", max_length=120)
    photo = models.ImageField("Fotografia perfil", upload_to="profile/", blank=True)
    short_intro = models.TextField("Introdusaun badak", max_length=300)
    biography = models.TextField("Biografia", blank=True)
    birth_date = models.DateField("Data moris (opsionál)", null=True, blank=True)
    place_of_birth = models.CharField("Fatin moris", max_length=120, blank=True)
    email = models.EmailField("Email")
    phone = models.CharField("Telefone", max_length=30, blank=True)
    about_description = models.TextField("Deskrisaun kona-ba an rasik", blank=True)
    github_url = models.URLField("Link GitHub", blank=True)
    linkedin_url = models.URLField("Link LinkedIn", blank=True)
    cv = models.FileField("File CV (PDF)", upload_to="cv/", blank=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField("Naran instituisaun", max_length=150)
    level = models.CharField("Nivel edukasaun", max_length=100)
    start_year = models.PositiveSmallIntegerField("Tinan hahú")
    end_year = models.PositiveSmallIntegerField("Tinan remata", null=True, blank=True,
                                                help_text="Husik mamuk se seidauk remata.")

    class Meta:
        ordering = ["-start_year"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.level} - {self.institution}"

    def clean(self):
        if self.end_year and self.start_year and self.end_year < self.start_year:
            raise ValidationError({"end_year": "Tinan remata labele ki'ik liu tinan hahú."})


class Skill(models.Model):
    name = models.CharField("Naran abilidade", max_length=60)
    level = models.PositiveSmallIntegerField(
        "Nivel (0-100)", default=50,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )

    class Meta:
        ordering = ["-level", "name"]

    def __str__(self):
        return f"{self.name} ({self.level}%)"


class Project(models.Model):
    title = models.CharField("Naran projetu", max_length=150)
    description = models.TextField("Deskrisaun projetu")
    image = models.ImageField("Fotografia projetu", upload_to="projects/", blank=True)
    technologies = models.CharField("Teknolojia ne'ebé uza", max_length=200,
                                    help_text="Fahe ho vírgula. Ezemplu: Python, Django, MySQL")
    link = models.URLField("Link projetu", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]


class Experience(models.Model):
    organization = models.CharField("Instituisaun / empresa", max_length=150)
    position = models.CharField("Kargu servisu", max_length=120)
    start_date = models.DateField("Data hahú")
    end_date = models.DateField("Data remata", null=True, blank=True)
    description = models.TextField("Deskrisaun esperiénsia", blank=True)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.position} - {self.organization}"

    def clean(self):
        if self.end_date and self.start_date and self.end_date < self.start_date:
            raise ValidationError({"end_date": "Data remata labele antes data hahú."})


class ContactMessage(models.Model):
    name = models.CharField("Naran", max_length=100)
    email = models.EmailField("Email")
    subject = models.CharField("Assuntu", max_length=150)
    message = models.TextField("Mensajen")
    created_at = models.DateTimeField("Data haruka", auto_now_add=True)
    is_read = models.BooleanField("Lee ona", default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.subject}"

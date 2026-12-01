import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100, verbose_name="Naran")),
                ("email", models.EmailField(max_length=254, verbose_name="Email")),
                ("subject", models.CharField(max_length=150, verbose_name="Assuntu")),
                ("message", models.TextField(verbose_name="Mensajen")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Data haruka")),
                ("is_read", models.BooleanField(default=False, verbose_name="Lee ona")),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Education",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("institution", models.CharField(max_length=150, verbose_name="Naran instituisaun")),
                ("level", models.CharField(max_length=100, verbose_name="Nivel edukasaun")),
                ("start_year", models.PositiveSmallIntegerField(verbose_name="Tinan hahú")),
                ("end_year", models.PositiveSmallIntegerField(blank=True, help_text="Husik mamuk se seidauk remata.", null=True, verbose_name="Tinan remata")),
            ],
            options={"verbose_name_plural": "Education", "ordering": ["-start_year"]},
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("organization", models.CharField(max_length=150, verbose_name="Instituisaun / empresa")),
                ("position", models.CharField(max_length=120, verbose_name="Kargu servisu")),
                ("start_date", models.DateField(verbose_name="Data hahú")),
                ("end_date", models.DateField(blank=True, null=True, verbose_name="Data remata")),
                ("description", models.TextField(blank=True, verbose_name="Deskrisaun esperiénsia")),
            ],
            options={"ordering": ["-start_date"]},
        ),
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120, verbose_name="Naran kompletu")),
                ("title", models.CharField(max_length=120, verbose_name="Títulu / profisaun")),
                ("photo", models.ImageField(blank=True, upload_to="profile/", verbose_name="Fotografia perfil")),
                ("short_intro", models.TextField(max_length=300, verbose_name="Introdusaun badak")),
                ("biography", models.TextField(blank=True, verbose_name="Biografia")),
                ("birth_date", models.DateField(blank=True, null=True, verbose_name="Data moris (opsionál)")),
                ("place_of_birth", models.CharField(blank=True, max_length=120, verbose_name="Fatin moris")),
                ("email", models.EmailField(max_length=254, verbose_name="Email")),
                ("phone", models.CharField(blank=True, max_length=30, verbose_name="Telefone")),
                ("about_description", models.TextField(blank=True, verbose_name="Deskrisaun kona-ba an rasik")),
                ("github_url", models.URLField(blank=True, verbose_name="Link GitHub")),
                ("linkedin_url", models.URLField(blank=True, verbose_name="Link LinkedIn")),
                ("cv", models.FileField(blank=True, upload_to="cv/", verbose_name="File CV (PDF)")),
            ],
            options={"verbose_name": "Profile", "verbose_name_plural": "Profile"},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=150, verbose_name="Naran projetu")),
                ("description", models.TextField(verbose_name="Deskrisaun projetu")),
                ("image", models.ImageField(blank=True, upload_to="projects/", verbose_name="Fotografia projetu")),
                ("technologies", models.CharField(help_text="Fahe ho vírgula. Ezemplu: Python, Django, MySQL", max_length=200, verbose_name="Teknolojia ne'ebé uza")),
                ("link", models.URLField(blank=True, verbose_name="Link projetu")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Skill",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=60, verbose_name="Naran abilidade")),
                ("level", models.PositiveSmallIntegerField(default=50, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(100)], verbose_name="Nivel (0-100)")),
            ],
            options={"ordering": ["-level", "name"]},
        ),
    ]

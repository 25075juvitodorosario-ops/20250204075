from datetime import date

from django.core.management.base import BaseCommand

from portfolio.models import Education, Experience, Profile, Project, Skill


class Command(BaseCommand):
    help = "Hatama dadus ezemplu (profile, education, skills, projects, experience)."

    def handle(self, *args, **options):
        if not Profile.objects.exists():
            Profile.objects.create(
                full_name="Naran Kompletu Ita-nia",
                title="Web Developer",
                photo="profile/foto_perfil.jpg",
                short_intro="Hau dezenvolve website ho Python no Django. Hau gosta halo sistema ne'ebé simples, lais no fasil atu uza.",
                biography="Hau estudante teknolojia informasaun ne'ebé interesadu iha dezenvolvimentu web. Hau aprende no pratika Python, Django, HTML, CSS, JavaScript no MySQL liuhusi projetu reál.",
                birth_date=date(2002, 1, 1),
                place_of_birth="Dili, Timor-Leste",
                email="email@ezemplu.com",
                phone="+670 7700 0000",
                github_url="https://github.com/",
                linkedin_url="https://www.linkedin.com/",
                about_description="Hau gosta aprende buat foun, servisu iha ekipa no rezolve problema ho kódigu. Objetivu hau nian: sai programadór profisionál.",
            )
        if not Education.objects.exists():
            Education.objects.create(institution="Universidade Nasionál", level="Licenciatura Informatika", start_year=2022, end_year=None)
            Education.objects.create(institution="Eskola Sekundária", level="Ensinu Sekundáriu Jerál", start_year=2019, end_year=2022)
        if not Skill.objects.exists():
            for name, level in [("Python", 80), ("Django", 75), ("HTML", 90), ("CSS", 80),
                                ("JavaScript", 65), ("MySQL", 75), ("PHP", 60)]:
                Skill.objects.create(name=name, level=level)
        if not Project.objects.exists():
            Project.objects.create(
                title="Sistema Jestaun Estudante",
                description="Aplikasaun web atu rejistu estudante, nota no horáriu ho login administradór.",
                technologies="Python, Django, MySQL, Bootstrap",
                link="https://github.com/",
            )
            Project.objects.create(
                title="Website Portofóliu Pessoál",
                description="Website ida ne'ebé aprezenta perfil, edukasaun, abilidade no projetu, ho formuláriu kontaktu.",
                technologies="Django, HTML, CSS, JavaScript",
                link="",
            )
        if not Experience.objects.exists():
            Experience.objects.create(
                organization="Estájiu Ministériu / Empresa",
                position="Estajiáriu IT",
                start_date=date(2025, 6, 1),
                end_date=date(2025, 8, 31),
                description="Apoia manutensaun komputadór no dezenvolve pájina web ba instituisaun.",
            )
        self.stdout.write(self.style.SUCCESS("Dadus ezemplu hatama ho susesu."))

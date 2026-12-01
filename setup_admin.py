from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Kria (ka reset) konta administradór. Default: username=admin, password=admin12345"

    def add_arguments(self, parser):
        parser.add_argument("--username", default="admin")
        parser.add_argument("--password", default="admin12345")
        parser.add_argument("--email", default="admin@portfolio.local")

    def handle(self, *args, **opts):
        User = get_user_model()
        user, created = User.objects.get_or_create(
            username=opts["username"],
            defaults={"email": opts["email"], "is_staff": True, "is_superuser": True},
        )
        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.set_password(opts["password"])
        user.save()
        verb = "kria" if created else "reset password"
        self.stdout.write(self.style.SUCCESS(
            f"Admin '{opts['username']}' {verb} ho susesu. Troka password iha Admin > CHANGE PASSWORD."))

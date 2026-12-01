import sys
from copy import copy

from django.apps import AppConfig


def _patch_context_copy_for_python_314():
    """
    Django 4.2 la kompatível ho Python 3.14 iha BaseContext.__copy__
    (erru: 'super' object has no attribute 'dicts'). Patch ne'e hadi'a ida ne'e.
    Se uza Python 3.12/3.13, patch la lao.
    """
    if sys.version_info < (3, 14):
        return
    from django.template.context import BaseContext

    def __copy__(self):
        duplicate = BaseContext()
        duplicate.__class__ = self.__class__
        duplicate.__dict__ = copy(self.__dict__)
        duplicate.dicts = self.dicts[:]
        return duplicate

    BaseContext.__copy__ = __copy__


class PortfolioConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "portfolio"
    verbose_name = "Portfolio"

    def ready(self):
        _patch_context_copy_for_python_314()

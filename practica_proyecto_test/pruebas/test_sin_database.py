import pytest
from django.contrib.auth.models import User


@pytest.mark.django_db
def test_usuarios():
    assert User.objects.count() == 0
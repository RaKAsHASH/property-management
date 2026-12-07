
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from properties.models import Unit

from .models import Contract


def count_months_between(start_date, end_date):
    return (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month) + 1


@transaction.atomic
def create_contract(*, member, unit, start_date, end_date, monthly_rent=None):
    unit = Unit.objects.select_for_update().get(pk=unit.pk)

    already_booked = Contract.objects.filter(
        unit=unit,
        start_date__lte=end_date,
        end_date__gte=start_date,
    ).exists()
    if already_booked:
        raise ValidationError({"unit": ["This unit is already booked for overlapping dates."]})

    if monthly_rent is None:
        monthly_rent = unit.monthly_rent

    total_value = monthly_rent * count_months_between(start_date, end_date)

    contract = Contract.objects.create(
        member=member,
        unit=unit,
        start_date=start_date,
        end_date=end_date,
        monthly_rent=monthly_rent,
        total_value=total_value,
    )

    today = timezone.localdate()
    if start_date <= today <= end_date:
        unit.status = Unit.Status.OCCUPIED
        unit.save(update_fields=["status"])

    return contract
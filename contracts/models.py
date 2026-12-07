from django.db import models

# Create your models here.


class Contract(models.Model):
    member = models.ForeignKey("members.Member", on_delete=models.PROTECT, related_name="contracts")
    unit = models.ForeignKey("properties.Unit",   on_delete=models.PROTECT, related_name="contracts")
    start_date = models.DateField()
    end_date = models.DateField()
    monthly_rent = models.DecimalField(max_digits=10, decimal_places=2)
    total_value = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(end_date__gte=models.F("start_date")),
                name="contract_end_not_before_start",
            ),
        ]


    def __str__(self):
        return f"{self.member}: {self.unit}"
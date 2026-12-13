from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']
        verbose_name = "Department"
        verbose_name_plural = "Departments"

    def __str__(self):
        return self.name


class Part(models.Model):
    code = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=200)
    weight = models.PositiveBigIntegerField()  # weight in grams

    class Meta:
        ordering = ['code']
        verbose_name = "Part"
        verbose_name_plural = "Parts"

    def __str__(self):
        return self.code


class Machine(models.Model):
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='machines')
    serial_number = models.CharField(max_length=100, unique=True)
    installation_date = models.DateField()
    active = models.BooleanField(default=True)
    parts = models.ManyToManyField(Part, through='Capability', related_name='machines')

    class Meta:
        ordering = ['serial_number']
        verbose_name = "Machine"
        verbose_name_plural = "Machines"

    def __str__(self):
        return self.serial_number


class Capability(models.Model):
    machine = models.ForeignKey(
        Machine, on_delete=models.CASCADE, related_name="capabilities"
    )
    part = models.ForeignKey(
        Part, on_delete=models.CASCADE, related_name="capabilities"
    )
    cycle_time_seconds = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["machine", "part"], name="unique_machine_part"
            )
        ]
        verbose_name = "Capability"
        verbose_name_plural = "Capabilities"

    def __str__(self):
        return f"{self.machine} -> {self.part}"


class Batch(models.Model):
    machine = models.ForeignKey(Machine, on_delete=models.PROTECT, related_name='batches')
    part = models.ForeignKey(Part, on_delete=models.PROTECT, related_name='batches')
    quantity_produced = models.PositiveIntegerField()
    start = models.DateTimeField()
    end = models.DateTimeField()

    class Meta:
        ordering = ['-start']  # descending order
        verbose_name = "Batch"
        verbose_name_plural = "Batches"

    def __str__(self):
        return f"Batch {self.id} - {self.part} - {self.machine}"
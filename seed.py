import random
from datetime import date, timedelta
from django.utils import timezone
from produzione.models import Batch, Capability, Department, Machine, Part

random.seed(42)

departments = {}
for name in ["Turning", "Milling", "Assembly"]:
    departments[name], _ = Department.objects.get_or_create(name=name)

parts_data = [
    ("P-100", "Drive shaft", 1200),
    ("P-101", "Bronze bushing", 150),
    ("P-200", "Support flange", 800),
    ("P-201", "Base plate", 2500),
    ("P-300", "Gearbox assembly", 4300),
    ("P-301", "Protective cover", 1800),
]
parts = {}
for code, description, weight in parts_data:
    parts[code], _ = Part.objects.get_or_create(
        code=code,
        defaults={"description": description, "weight": weight},
    )

machines_data = [
    ("TRN-001", "Turning", date(2018, 3, 12), True),
    ("TRN-002", "Turning", date(2020, 9, 1), True),
    ("MIL-001", "Milling", date(2019, 6, 20), True),
    ("MIL-002", "Milling", date(2015, 1, 15), False),
    ("ASM-001", "Assembly", date(2021, 11, 5), True),
]
machines = {}
for serial_number, department, installation_date, active in machines_data:
    machines[serial_number], _ = Machine.objects.get_or_create(
        serial_number=serial_number,
        defaults={
            "department": departments[department],
            "installation_date": installation_date,
            "active": active,
        },
    )

capabilities_data = {
    "TRN-001": [("P-100", 90), ("P-101", 45)],
    "TRN-002": [("P-100", 80), ("P-101", 50)],
    "MIL-001": [("P-200", 120), ("P-201", 200)],
    "MIL-002": [("P-200", 150)],
    "ASM-001": [("P-300", 600), ("P-301", 300)],
}
for serial_number, entries in capabilities_data.items():
    for code, cycle_time in entries:
        Capability.objects.get_or_create(
            machine=machines[serial_number],
            part=parts[code],
            defaults={"cycle_time_seconds": cycle_time},
        )

if not Batch.objects.exists():
    now = timezone.now()
    batches = []
    for serial_number, entries in capabilities_data.items():
        machine = machines[serial_number]
        if not machine.active:
            continue
        for code, _ in entries:
            for _ in range(3):
                start = now - timedelta(
                    days=random.randint(1, 30), hours=random.randint(0, 12)
                )
                batches.append(
                    Batch(
                        machine=machine,
                        part=parts[code],
                        quantity_produced=random.randint(50, 500),
                        start=start,
                        end=start + timedelta(hours=random.randint(2, 8)),
                    )
                )
    Batch.objects.bulk_create(batches)

print(
    f"Departments: {Department.objects.count()}, Parts: {Part.objects.count()}, "
    f"Machines: {Machine.objects.count()}, "
    f"Capabilities: {Capability.objects.count()}, Batches: {Batch.objects.count()}"
)
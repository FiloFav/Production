from django.db.models import Q, F, Count, Sum, Avg, Max, Min, Prefetch, Exists, OuterRef
from django.utils import timezone
from datetime import timedelta
from produzione.models import Department, Part, Machine, Capability, Batch

# Macchinari attivi
Machine.objects.filter(active=True)

# Doppio underscore: attraverso la FK, macchinari del reparto "Tornitura"
Machine.objects.filter(department__name="Turning")

# Lookup: nome del reparto che contiene una stringa (case-insensitive)
Machine.objects.filter(department__name__icontains="turn")

# Attraverso la M2M: macchinari che sanno produrre un certo pezzo
Machine.objects.filter(parts__code="P-100")

# Attraverso il related_name inverso: reparti che hanno almeno un macchinario attivo
Department.objects.filter(machines__active=True).distinct()
# OTTIMIZZAZIONE: il filtro sulla relazione inversa fa un JOIN che duplica i reparti
# (uno per macchinario attivo), quindi serve distinct(), che costringe il DB a deduplicare.
# Con Exists il DB usa una sottoquery che si ferma al primo match, senza JOIN né distinct:
Department.objects.filter(
    Exists(Machine.objects.filter(department=OuterRef("pk"), active=True))
)

# Date: macchinari installati prima del 2020
Machine.objects.filter(installation_date__lt="2020-01-01")

# exclude
Machine.objects.exclude(active=True)

# Q con OR: macchinari inattivi oppure installati prima del 2015
Machine.objects.filter(Q(active=False) | Q(installation_date__year__lt=2015))

# Q con AND e NOT
Machine.objects.filter(Q(active=True) & ~Q(department__name="Turning"))

# F: confronto tra due campi dello stesso record
# Lotti la cui fine è successiva all'inizio di oltre 8 ore
Batch.objects.filter(end__gt=F("start") + timedelta(hours=8))

# Lotti dell'ultima settimana
Batch.objects.filter(start__gte=timezone.now() - timedelta(days=7))

# Lotti con più di 1000 pezzi prodotti, pezzo con peso maggiore di 500 grammi
Batch.objects.filter(quantity_produced__gt=1000, part__weight__gt=500)

# Tutti i codici dei pezzi producibili da un macchinario
Machine.objects.get(serial_number="TRN-001").parts.values_list("code", flat=True)
# OTTIMIZZAZIONE: sono 2 query (una per get() e una per i pezzi)
# Parto da Part e faccio una sola query
Part.objects.filter(machines__serial_number="TRN-001").values_list("code", flat=True)

# Senza select_related: 1 query + 1 per ogni macchinario (problema N+1)
for m in Machine.objects.all():
    print(m.department.name)

# Con select_related: 1 sola query
for m in Machine.objects.select_related("department"):
    print(m.serial_number, m.department.name)

# Reparti con i loro macchinari: 2 query totali invece di N+1
for d in Department.objects.prefetch_related("machines"):
    print(d.name, [m.serial_number for m in d.machines.all()])
# OTTIMIZZAZIONE: le query sono 2, ma il prefetch carica ogni Machine con tutte le colonne
# anche se serve solo serial_number. Con Prefetch si limitano i campi (la FK "department"
# va inclusa, altrimenti Django fa una query per ogni oggetto per ricavarla):
for d in Department.objects.prefetch_related(
    Prefetch("machines", queryset=Machine.objects.only("id", "serial_number", "department"))
):
    print(d.name, [m.serial_number for m in d.machines.all()])

# M2M: macchinari con i loro pezzi
Machine.objects.prefetch_related("parts")

# Combinazione con select_related
Machine.objects.select_related("department").prefetch_related("parts", "batches")

# Numero di macchinari per reparto
Department.objects.annotate(n_machines=Count("machines"))

# Count macchinari attivi
Department.objects.annotate(
    n_active=Count("machines", filter=Q(machines__active=True))
)

# Numero di pezzi abilitati per macchinario, ordinato
Machine.objects.annotate(n_parts=Count("parts")).order_by("-n_parts")

# Si può filtrare sull'annotazione: macchinari con più di 3 pezzi
Machine.objects.annotate(n_parts=Count("parts")).filter(n_parts__gt=3)

# Totale pezzi prodotti per macchinario
Machine.objects.annotate(total=Sum("batches__quantity_produced"))

# Con F: peso totale prodotto per lotto (grammi)
Batch.objects.annotate(total_weight=F("quantity_produced") * F("part__weight"))

# annotate + values = GROUP BY: totale prodotto per pezzo
Batch.objects.values("part__code").annotate(total=Sum("quantity_produced"))

# Tempo ciclo medio per pezzo, tra tutti i macchinari abilitati
Part.objects.annotate(avg_cycle=Avg("capabilities__cycle_time_seconds"))

# Totale pezzi prodotti in assoluto
Batch.objects.aggregate(total=Sum("quantity_produced"))

# Più aggregazioni insieme
Batch.objects.aggregate(
    n_batches=Count("id"),
    total=Sum("quantity_produced"),
    average=Avg("quantity_produced"),
    maximum=Max("quantity_produced"),
)

# Su un queryset filtrato: pezzi prodotti da un macchinario nell'ultimo mese
Batch.objects.filter(
    machine__serial_number="TRN-001",
    start__gte=timezone.now() - timedelta(days=30),
).aggregate(total=Sum("quantity_produced"))

# Peso totale prodotto (somma di un'espressione con F)
Batch.objects.aggregate(total_weight=Sum(F("quantity_produced") * F("part__weight")))
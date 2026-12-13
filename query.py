from django.db.models import Q, F, Count, Sum, Avg, Max, Min, Prefetch
from django.utils import timezone
from datetime import timedelta
from produzione.models import Reparto, Pezzo, Macchinario, Abilitazione, Lotto

# Macchinari attivi
Macchinario.objects.filter(attivo=True)

# Doppio underscore: attraverso la FK, macchinari del reparto "Tornitura"
Macchinario.objects.filter(reparto__nome="Tornitura")

# Lookup: nome del reparto che contiene una stringa (case-insensitive)
Macchinario.objects.filter(reparto__nome__icontains="torn")

# Attraverso la M2M: macchinari che sanno produrre un certo pezzo
Macchinario.objects.filter(pezzi__codice="P-001")

# Attraverso il related_name inverso: reparti che hanno almeno un macchinario attivo
Reparto.objects.filter(macchinari__attivo=True).distinct()

# Date: macchinari installati prima del 2020
Macchinario.objects.filter(data_installazione__lt="2020-01-01")

# exclude
Macchinario.objects.exclude(attivo=True)

# Q con OR: macchinari inattivi oppure installati prima del 2015
Macchinario.objects.filter(Q(attivo=False) | Q(data_installazione__year__lt=2015))

# Q con AND e NOT
Macchinario.objects.filter(Q(attivo=True) & ~Q(reparto__nome="Tornitura"))

# F: confronto tra due campi dello stesso record
# Lotti la cui fine è successiva all'inizio di oltre 8 ore
Lotto.objects.filter(fine__gt=F("inizio") + timedelta(hours=8))

# Lotti dell'ultima settimana
Lotto.objects.filter(inizio__gte=timezone.now() - timedelta(days=7))

# Lotti con più di 1000 pezzi prodotti, pezzo con peso maggiore di 500 grammi
Lotto.objects.filter(quantita_prodotta__gt=1000, pezzo__peso__gt=500)

# Tutti i codici dei pezzi producibili da un macchinario
Macchinario.objects.get(matricola="M-100").pezzi.values_list("codice", flat=True)

# Senza select_related: 1 query + 1 per ogni macchinario (problema N+1)
for m in Macchinario.objects.all():
    print(m.reparto.nome)

# Con select_related: 1 sola query
for m in Macchinario.objects.select_related("reparto"):
    print(m.matricola, m.reparto.nome)

# Reparti con i loro macchinari: 2 query totali invece di N+1
for r in Reparto.objects.prefetch_related("macchinari"):
    print(r.nome, [m.matricola for m in r.macchinari.all()])

# M2M: macchinari con i loro pezzi
Macchinario.objects.prefetch_related("pezzi")

# Combinazione con select_related
Macchinario.objects.select_related("reparto").prefetch_related("pezzi", "lotti")

# Numero di macchinari per reparto
Reparto.objects.annotate(n_macchinari=Count("macchinari"))

# Count macchinari attivi
Reparto.objects.annotate(
    n_attivi=Count("macchinari", filter=Q(macchinari__attivo=True))
)

# Numero di pezzi abilitati per macchinario, ordinato
Macchinario.objects.annotate(n_pezzi=Count("pezzi")).order_by("-n_pezzi")

# Si può filtrare sull'annotazione: macchinari con più di 3 pezzi
Macchinario.objects.annotate(n_pezzi=Count("pezzi")).filter(n_pezzi__gt=3)

# Totale pezzi prodotti per macchinario
Macchinario.objects.annotate(totale=Sum("lotti__quantita_prodotta"))

# Con F: peso totale prodotto per lotto (grammi)
Lotto.objects.annotate(peso_totale=F("quantita_prodotta") * F("pezzo__peso"))

# annotate + values = GROUP BY: totale prodotto per pezzo
Lotto.objects.values("pezzo__codice").annotate(totale=Sum("quantita_prodotta"))

# Tempo ciclo medio per pezzo, tra tutti i macchinari abilitati
Pezzo.objects.annotate(ciclo_medio=Avg("abilitazioni__tempo_ciclo_secondi"))

# Totale pezzi prodotti in assoluto
Lotto.objects.aggregate(totale=Sum("quantita_prodotta"))

# Più aggregazioni insieme
Lotto.objects.aggregate(
    n_lotti=Count("id"),
    totale=Sum("quantita_prodotta"),
    media=Avg("quantita_prodotta"),
    massimo=Max("quantita_prodotta"),
)

# Su un queryset filtrato: pezzi prodotti da un macchinario nell'ultimo mese
Lotto.objects.filter(
    macchinario__matricola="M-100",
    inizio__gte=timezone.now() - timedelta(days=30),
).aggregate(totale=Sum("quantita_prodotta"))

# Peso totale prodotto (somma di un'espressione con F)
Lotto.objects.aggregate(peso_tot=Sum(F("quantita_prodotta") * F("pezzo__peso")))
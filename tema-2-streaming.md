# Tema 2: Streamingtjänsten

Det här är gruppens **examinerande gruppuppgift**. Er grupp genomför endast detta tema. Gemensamma bedömningskrav samt information om redovisning och inlämning finns i informationsbladet för gruppuppgiften. Här står de krav som gäller specifikt för ert tema.

## Uppdraget

En streamingtjänst säljer tre abonnemang: `bas`, `standard` och `premium`. Tjänsten vill ge rätt erbjudande till dem som tittar mycket, dem som kan uppgradera och dem som har slutat titta.

Ni bygger kampanjverktyget som läser in prenumerantfilen, delar in prenumeranterna i segment och tar fram en lista per kampanj.

## Kunddatan

En kund är i ert tema en **prenumerant**. Kundklassen ska ha de här fälten:

| Fält | Typ | Betydelse |
| --- | --- | --- |
| `customer_id` | `str` | Unikt kundnummer |
| `name` | `str` | Prenumerantens namn |
| `city` | `str` | Hemstad |
| `plan` | `str` | Abonnemang: `bas`, `standard` eller `premium` |
| `hours_watched_month` | `float` | Tittade timmar den senaste månaden |
| `days_since_last_stream` | `int` | Dagar sedan prenumeranten senast tittade |

Så här kan filen börja:

```csv
customer_id,name,city,plan,hours_watched_month,days_since_last_stream
S001,Elin Berg,Göteborg,bas,46.5,1
S002,Jamal Hassan,Borås,premium,2.0,21
S003,Tove Nyström,Göteborg,standard,0,75
```

Testdatan skriver ni själva: minst 12 giltiga prenumeranter, minst en i varje segment, och minst en ogiltig rad.

När ni läser `plan`: ta bort mellanslag och gör texten till små bokstäver med `strip()` och `lower()`. Då räknas `Premium`, `PREMIUM` och ` premium ` som `premium`. Okänt abonnemang är fortfarande ogiltigt.

## Segment och ordning

Bygg **exakt de här tre** kampanjsegmenten, plus Övriga sist. Programmet tar första träffen. Gränserna är inklusive.

| Ordning | Segment | Klassnamn | Regel | Kampanj |
| --- | --- | --- | --- | --- |
| 1 | Vilande prenumerant | `DormantSubscriber` | `days_since_last_stream >= 30` | “Det här har du missat”-utskick |
| 2 | Uppgraderingskandidat | `UpgradeCandidate` | `plan` är `bas` och `hours_watched_month >= 20` | Erbjudande om standard eller premium |
| 3 | Storkonsument | `HeavyViewer` | `hours_watched_month >= 30` | Tidig tillgång till nya serier |
| 4 | Övriga | `OtherSubscriber` | Alla som blir kvar | Ingen kampanj just nu |

## Kampanjlistan

Tjänsten vill börja med utskicket till vilande prenumeranter. Listan som skrivs till fil ska ha en rad per prenumerant, med minst kundnummer, namn, abonnemang och tittade timmar. Verktyget ska kunna skriva en lista för vilket segment som helst.

## Ogiltig data att fånga

- Tomt namn eller tomt kundnummer
- Ett abonnemang som inte är `bas`, `standard` eller `premium` efter `strip` och `lower`
- Negativt antal timmar eller dagar, eller ett värde som inte går att tolka som ett tal

## Vid redovisningen

Var beredda att förklara var `plan` städas, och varför det ska ske på ett enda ställe.

## Guide: bygg det steg för steg

Följ stegen i ordning och kör programmet efter varje steg. Här står *vad* som ska göras och *vad som ska finnas*. Koden skriver ni själva. Den gemensamma arbetsguiden med filstruktur och arbetsfördelning finns i `guide.md`.

### Steg 1: Förbered innan ni skriver klasser (lektion 1–6)

1. Skapa en projektmapp med `customer.py`, `segments.py`, `campaign.py`, `main.py` och en CSV-fil, till exempel `subscribers.csv`.
2. Skriv CSV-filen med rubrikraden ovan. Använd testfallen längst ner som underlag. Ni behöver minst 12 giltiga prenumeranter och minst en ogiltig rad.
3. Rita på papper vilken ordning segmenten testas i och vilka fält varje regel läser: `days_since_last_stream` för Vilande, `plan` och `hours_watched_month` för Uppgradering, bara `hours_watched_month` för Storkonsument.

### Steg 2: Prenumerantklassen i `customer.py` (lektion 7)

- Skapa klassen `Subscriber` med de sex fälten i tabellen.
- Skriv en `__init__` som tar emot alla sex.
- Skriv en `__str__` som visar kundnummer, namn och abonnemang.
- Skapa tre prenumeranter i `main.py` och skriv ut dem.

### Steg 3: Validering med property (lektion 8)

- Gör `name` och `customer_id` till `@property` med `setter`. Tomt värde ska ge ett fel.
- Gör även `plan` till en property. Städa värdet med `strip()` och `lower()` **här, på ett enda ställe**, innan ni kontrollerar det. Giltiga värden är `bas`, `standard` och `premium`. Allt annat är ogiltigt.
- Validera `hours_watched_month` och `days_since_last_stream` (får inte vara negativa).
- Valideringen ska köras redan när prenumeranten skapas. Låt `__init__` sätta värdena via propertyn.

### Steg 4: Ert eget undantag (lektion 10)

- Skapa `InvalidSubscriberDataError` som ärver från `Exception`.
- Låt alla valideringsfel kasta det, med en text som säger vilket fält och vad som var fel.
- CSV ger bara text. Tänk på att `int()` och `float()` kan ge `ValueError` om texten inte är ett tal. Gör om det till ert undantag eller fånga båda vid inläsningen.

### Steg 5: Segmenten i `segments.py` (lektion 9)

- Skapa basklassen `Segment` med namn, beskrivning och en `matches(customer)` som subklasserna överskuggar.
- Skapa subklasserna i den här ordningen, var och en med sin egen regel:
  1. `DormantSubscriber`: dagar sedan senaste streaming är minst 30
  2. `UpgradeCandidate`: abonnemanget är `bas` och minst 20 timmar tittade
  3. `HeavyViewer`: minst 30 timmar tittade
  4. `OtherSubscriber`: returnerar alltid `True`
### Steg 6: `Campaign` i `campaign.py` (lektion 8–9)

- `Campaign` äger en lista med segmenten (i rätt ordning, Övriga sist) och en lista med prenumeranter.
- En metod tar en prenumerant och går igenom segmenten i ordning. Första segmentet som säger `True` från `matches` vinner. Ingen `isinstance`.
- Lägg till metoder som: placerar alla prenumeranter, listar prenumeranterna i ett valt segment och räknar hur många som hamnat i varje segment.

### Steg 7: Läs in CSV (lektion 11)

- Använd `try`/`except` runt filläsningen. En fil som saknas ska ge ett tydligt fel.
- Kontrollera rubrikraden. Saknas en kolumn avbryter ni hela inläsningen.
- Skapa en prenumerant per rad. Ger raden ett fel: skriv radnummer och orsak, hoppa över raden och fortsätt med nästa.

### Steg 8: Skriv kampanjlistan

- Användaren väljer ett segment. Skriv en CSV med rubrikrad och en rad per prenumerant: `customer_id`, `name`, `plan`, `hours_watched_month`.
- Använd `try`/`except` runt skrivningen.
- Testa med flera olika segment, inte bara “Vilande”.

### Steg 9: Huvudprogram och test

- Bygg en meny eller ett skript med: läs in fil, visa antal per segment, lista ett segment, skriv kampanjlista.
- Kör programmet med testfallen nedan och kontrollera att varje prenumerant hamnar rätt.

| Abonnemang | Timmar | Dagar sedan streaming | Förväntat segment | Vad det testar |
| --- | --- | --- | --- | --- |
| `bas` | 46.5 | 1 | `UpgradeCandidate` | Även storkonsument, men uppgradering ligger först |
| `bas` | 25 | 30 | `DormantSubscriber` | Gränsen 30 ingår, och vilande går före uppgradering |
| `bas` | 20 | 5 | `UpgradeCandidate` | Gränsen 20 ingår |
| `standard` | 20 | 5 | `OtherSubscriber` | Rätt timmar men fel abonnemang |
| `premium` | 30 | 2 | `HeavyViewer` | Gränsen 30 ingår |
| ` Premium ` | 31 | 3 | `HeavyViewer` | Mellanslag och stor bokstav städas bort |
| `premium` | 2 | 21 | `OtherSubscriber` | Tittar lite men inte inaktiv nog |
| `gratis` | 10 | 5 | *ogiltig rad* | Okänt abonnemang hoppas över |

### Steg 10: Inlämning

- Var beredda att förklara frågan under “Vid redovisningen”.
- Gå igenom checklistan i gruppuppgiften innan ni lämnar in koden.

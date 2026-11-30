---
name: "Examinerande gruppuppgift"
description: Varje grupp genomför ett tilldelat tema och redovisar muntligt den 17 december. Betyg IG eller G.
available_from: 2026-11-23T08:00:00Z
due_datetime: 2026-12-17T23:59:00Z
is_group: true
grading_scale: IG_G
is_published: true
---

# Gruppuppgift: kampanjverktyg

Varje grupp får **ett tema** och bygger ett kampanjverktyg för den verksamheten. Verktyget läser in kunder från en CSV-fil, placerar varje kund i ett segment och skriver en kampanjlista. Ni lämnar in en gemensam inlämning. Alla skriver kod, och alla talar vid redovisningen.

| | |
| --- | --- |
| Inlämning | 17 december, senast kl. 23:59 |
| Redovisning | 17 december, cirka 10 minuter plus frågor |
| Betyg | IG eller G |
| Grupp | 3 eller 4 personer |

Betyget bygger på lektion 1–10 och filhantering från lektion 11. Börja med data och regler, och bygg klasserna när de är genomgångna.

Ert tema står i temafilen: verksamheten, fälten, segmenten, ordningen och kampanjlistan. Längst ned i temafilen finns en steg-för-steg-guide med testfall. Den gemensamma arbetsguiden ligger i `guide.md`.

## Ert tema

Läraren delar ut ett tema. Gruppen gör det temat.

| Tema | Verksamhet | Kunderna är | Fil |
| --- | --- | --- | --- |
| 1 | Gymkedjan | Medlemmar | `tema-1-gymkedjan.md` |
| 2 | Streamingtjänsten | Prenumeranter | `tema-2-streamingtjansten.md` |
| 3 | Nätbutiken | Kunder som beställer och returnerar | `tema-3-natbutiken.md` |
| 4 | Matkassen | Prenumeranter | `tema-4-matkassen.md` |
| 5 | Hotellkedjan | Gäster | `tema-5-hotellkedjan.md` |
| 6 | Mobiloperatören | Abonnenter | `tema-6-mobiloperatoren.md` |
| 7 | Försäkringsbolaget | Försäkringstagare | `tema-7-forsakringsbolaget.md` |
| 8 | Kundklubben | Klubbmedlemmar i en matbutikskedja | `tema-8-kundklubben.md` |

Där temat har andra fältnamn använder ni dem. Kraven här gäller alla teman.

## Vad verktyget ska kunna

1. Läsa in kunder från en CSV-fil
2. Placera varje kund i ett segment
3. Lista kunderna i ett valt segment
4. Skriva en kampanjlista till en CSV-fil
5. Visa hur många kunder som hamnade i varje segment

En textmeny eller ett `main`-skript är båda godkända. Använd CSV. Temat visar rubrikraden.

## Klasserna

- En vanlig basklass, till exempel `Segment`, med namn och beskrivning
- Tre subklasser, era kampanjsegment. Varje subklass har en egen `matches`-metod
- Ett fjärde segment, Övriga, som ligger **sist** och tar alla som blir kvar
- Klassen `Campaign` äger segmenten och kunderna
- En kundklass med fälten från ert tema
- `@property` på minst ett fält som valideras, till exempel namn
- `__str__` eller `__repr__` så att kunder och segment går att skriva ut

En vanlig basklass räcker. Behöver två segment samma beräkning lägger ni den på ett ställe, till exempel i basklassen.

Varje kund hamnar i **exakt ett** segment. Programmet går igenom segmenten i temats ordning och tar första träffen. Loopen anropar `matches` på varje segment. Den använder inte `isinstance` och inte en lång `if` på kundtyp.

Dela koden i minst tre moduler, till exempel `customer.py`, `segments.py` och `campaign.py`.

## CSV-filen och ogiltig data

- Minst 12 giltiga kunder, och minst en kund i varje segment inklusive Övriga
- Minst en ogiltig rad, så att det går att visa att den hoppas över

Tomt namn, tomt kund-id och temats övriga ogiltiga värden ger ett tydligt undantag. Minst en undantagsklass ska vara er egen, till exempel `InvalidCustomerDataError`.

`try`/`except` ska ligga kring filläsning och filskrivning. En trasig rad hoppas över, med ett meddelande om varför, och resten av filen läses. Saknas en kolumn i rubriken får hela inläsningen avbrytas.

## För godkänt

- [ ] Basklass och tre segment med egna `matches`-regler
- [ ] Övriga sist, så att varje kund hamnar i ett segment
- [ ] `Campaign` som äger segment och kunder
- [ ] Kundklass med temats fält, `@property` och `__str__` eller `__repr__`
- [ ] Loopen anropar samma metod på alla segment
- [ ] Inläsning från CSV och kampanjlista till CSV, båda med `try`/`except`
- [ ] Minst en egen undantagsklass, och en ogiltig rad som hoppas över
- [ ] Minst 12 giltiga kunder, varje segment representerat
- [ ] Utskrift av hur många kunder som hamnade i varje segment
- [ ] Minst tre moduler, och programmet går att köra

## Så här kan ni lägga upp arbetet

Grupperna sätts den 23 november. Dela efter delar av programmet, och läs varandras kod. Den som skrivit en del är också den som visar den.

| När | Vad ni gör |
| --- | --- |
| 27-29 nov | Läs temat, skriv CSV-filen och skissa reglerna |
| 30 nov–4 dec | Kundklass, segment, property och `Campaign` |
| 7 dec | Validering och egna undantag |
| 10–16 dec | Fil-inläsning och kampanjlista |
| 17 dec | Lämna in senast 23:59 och redovisa |

## Inlämning

En inlämning per grupp, senast **17 december klockan 23:59**: en zip-fil eller en länk till ett Git-repo med all källkod och CSV-filen.

## Redovisning den 17 december

Alla i gruppen talar. Ha projektet öppet och terminalen i rätt katalog.

1. Vad verktyget gör och vilka segment ni har, cirka 1 minut
2. Klasserna: basklass, subklasser, `Campaign` och property, cirka 3 minuter
3. Loopen som anropar `matches` på alla segment, cirka 2 minuter
4. Körning: läs in filen, visa ett segment, skriv en kampanjlista, cirka 3 minuter
5. Ett ogiltigt fall som fångas, cirka 1 minut

Kraschar något: säg vad ni förväntade er, visa felet och gå vidare.

## Betyg

IG eller G, på koden och redovisningen tillsammans. Gruppen får ett gemensamt betyg. Den som inte deltagit, eller inte kan förklara gruppens kod, kan få ett eget betyg. Vid IG får ni komplettera vid ett tillfälle.

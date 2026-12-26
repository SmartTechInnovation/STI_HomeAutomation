# 08. Reguli de dezvoltare

- **Stare:** reguli PROPUSE, aliniate deciziilor confirmate
- **Scop:** implementare fără ambiguități de frontieră și fără pierdere de date

## Reguli obligatorii

### Document și identități

1. `Project.xml` este sursa de adevăr pentru configurația proiectului.
2. `Uuid` identifică tipul; `IUuid` identifică instanța.
3. Nu se folosesc titluri, poziții sau indexuri filtrate ca referințe persistente.
4. Elementele necunoscute și referințele lipsă nu sunt șterse silențios.
5. Credențialele și binarele nu se adaugă în proiectul portabil.

### Configurator

6. QML trimite comenzi C++; nu modifică direct XML-ul.
7. Toate acțiunile editabile trec prin Undo/Redo.
8. Modelele QML derivă din document și nu dețin copii independente ale grafului.
9. Conexiunile folosesc numai `IUuid` și modelul `Input/Source@Ref` aprobat.
10. Duplicatele exacte sunt no-op și nu adaugă istoric Undo.
11. Ștergerea unui element și a referințelor dependente este o operație atomică.
12. Componentele de rețea, SSH și Cloud nu se introduc în modelul XML sau în view-uri.

### Runtime

13. Parsarea, rezolvarea referințelor și căutarea dependențelor se termină înaintea fluxului cald.
14. Propagarea valorilor folosește callback-uri directe; nu se fac lookup-uri după string la fiecare update.
15. Un semnal de referință are o singură valoare canonică pentru toate instanțele sale.
16. Un bloc Custom este accesat numai prin contractul public versionat.
17. Schedulerul, thread-urile și strategia anti-recursivitate trebuie decise înainte ca blocurile să presupună un model propriu.
18. O dependență nerezolvată nu este raportată ca pornire complet reușită.
19. Diagnosticarea nu poate bloca execuția; cozile și mesajele sunt limitate.
20. Modificările din diagnosticare sunt autorizate, vizibile și auditate.

### Biblioteci și UI

21. Fiecare pachet declară identitate, versiune, platformă și compatibilitate.
22. Bibliotecile incompatibile sau corupte nu sunt linkuite.
23. Migrațiile de schemă sunt explicite și testate cu proiecte vechi.
24. Cardurile UI nu accesează direct driverele, fișierele sau SSH.
25. Runtime-ul validează și autorizează comenzile primite din UI.
26. Cloud-ul nu este necesar pentru funcționarea locală.

## Reguli de lucru cu arhitectura

1. O funcționalitate nouă începe prin identificarea documentului de domeniu afectat.
2. Elementul este marcat **PROPUS** până la confirmarea explicită.
3. La decizie se actualizează textul, diagramele și registrul `07-decisions-risks.md`.
4. Nu se transformă o propunere în fapt existent fără dovadă în cod.
5. O modificare de contract include exemple de date, erori și compatibilitate.
6. O ambiguitate importantă este adăugată la întrebări deschise, nu rezolvată prin presupuneri în cod.

## Căi importante în Configurator

| Zonă | Cale |
| --- | --- |
| Pornire aplicație | `src/App/main.cpp`, `src/App/application.cpp` |
| Proiecte și taburi | `src/Components/ProjectManager/` |
| Document, identități, Undo | `src/Components/Project/` |
| Arbore XML | `src/Components/Document/` |
| Descriptori de blocuri | `src/Components/BlockManager/`, `templates/` |
| Descriptori de schemă | `src/Components/SchemaManager/` |
| Editor QML | `resources/qml/Components/Pages/EditorPage/` |
| Specificația conexiunilor | `docs/superpowers/specs/2026-12-19-connection-editor-design.md` |
| Arhitectură | `docs/architecture/` |

Runtime, Cloud și mobile nu au căi de sursă în materialul inspectat; nu trebuie create presupuneri despre structura lor pe baza Configuratorului.

## Cerințe minime pentru o schimbare

### Pentru model / conexiuni

- test de salvare și reîncărcare;
- test pentru duplicate, referințe lipsă și direcție invalidă;
- Undo/Redo pentru creare, ștergere și ștergere în cascadă;
- verificare cu porturi filtrate și ascunse;
- fără stare de graf independentă în QML.

### Pentru contracte Runtime / biblioteci

- exemplu de pachet și instanțiere;
- versiune și compatibilitate;
- comportament la dependență lipsă;
- teste pentru callback, multisursă și cicluri;
- reguli explicite de thread-safety și cleanup;
- diagnosticare a erorilor fără expunere de secrete.

### Pentru comunicație / securitate

- autentificare și criptare pe canalul potrivit;
- drepturi minime și respingerea comenzilor neautorizate;
- reconnect și resincronizare;
- timeout, mesaj invalid, limită de dimensiune și backpressure;
- fără parole sau tokenuri în loguri și `Project.xml`.

### Pentru UI

- API de card versionat;
- comportament la date lipsă și reconnect;
- actualizare de revizie UI;
- izolarea erorii unui card de logica Runtime;
- aceeași semantică a comenzilor pe web și mobil.

## Handoff pentru implementare

Un handoff util conține:

1. obiectivul și documentul de arhitectură afectat;
2. starea: existent, confirmat, propus sau nedecis;
3. fișierele/căile relevante și dependențele;
4. invariantele care nu pot fi schimbate;
5. scenariile de succes și eșec;
6. testele și dovada de verificare;
7. întrebările rămase și riscurile introduse.

## Acțiuni oprite până la clarificare

- Nu se definește un ABI Custom final înainte de Q-001…Q-005.
- Nu se implementează presupuneri de single-thread în blocuri înainte de decizia schedulerului.
- Nu se adaugă o limită arbitrară anti-ciclu fără semantica Runtime.
- Nu se oferă cardurilor `.js` acces direct la Runtime sau sistem.
- Nu se salvează parole în My Controllers sau proiect.
- Nu se tratează broadcast-ul ca autentificare.
- Nu se declară Runtime, Cloud sau mobile implementate fără surse și verificare.

## Definiția finalizării documentației

Arhitectura este coerentă când fiecare cerință confirmată are un responsabil, un contract sau o întrebare deschisă; deciziile nu se contrazic; riscurile majore au mitigare; iar pagina HTML redă același conținut ca fișierele Markdown.

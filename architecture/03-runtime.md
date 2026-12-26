# 03. STIx Runtime

- **Stare:** CONFIRMAT pentru comportamentul-țintă; nu au fost furnizate surse Runtime
- **Scop:** execuția determinată a proiectului, fără rezolvare de stringuri în fluxul cald

## Responsabilitate

Runtime-ul încarcă `Project.xml`, rezolvă dependențele, instanțiază blocurile și driverele, transformă referințele XML în legături directe și pornește execuția. După pornire, valoarea unui semnal se propagă prin callback-uri înregistrate, nu prin parsarea proiectului sau căutarea numelor la fiecare schimbare.

Runtime-ul este și serverul de diagnosticare, serverul interfeței generate și punctul de integrare cu echipamentele fizice.

## Containere interne propuse

| Componentă | Responsabilitate | Stare |
| --- | --- | --- |
| Project Loader | Citește documentul și raportează erori structurale fără a pierde date | PROPUS |
| Dependency Resolver | Inventariază tipurile și versiunile necesare | CONFIRMAT ca flux; implementare PROPUSĂ |
| Library Manager | Găsește, importă și administrează bibliotecile pe controller | CONFIRMAT |
| Native Loader | Linkuiește dinamic bibliotecile Custom | CONFIRMAT |
| Signal Registry | Deține semnalele de referință și identitățile rezolvate | CONFIRMAT conceptual |
| Graph Binder | Înlocuiește referințele cu pointeri/handle-uri și callback-uri | CONFIRMAT conceptual |
| Execution Engine | Programează driverele și procesarea amânată a blocurilor | PROPUS |
| Diagnostics Service | Publică semnale, IO, stare și loguri; primește comenzi autorizate | CONFIRMAT |
| UI Service | Generează și livrează UI-ul și fluxul live către web/mobile | CONFIRMAT |

Componentele sunt limite logice propuse, nu module deja existente.

## Modelul semnalului

Un **semnal de referință** deține valoarea canonică și lista abonatelor. Mai multe instanțe vizibile în proiect pot referi același semnal; ele nu dețin valori independente.

```mermaid
flowchart LR
    Driver[Driver Modbus] -->|SetValue| Ref[Semnal de referință\nvaloare canonică]
    Ref -->|callback direct| Instance[Altă instanță de semnal]
    Ref -->|callback direct| InputA[Input bloc A]
    Ref -->|callback direct| InputB[Input bloc B]
    InputA --> DecideA{Blocul decide}
    DecideA -->|Procesează acum| OutputA[Output / propagare]
    DecideA -->|Reține pentru mai târziu| StateA[Stare internă]
```

Reguli confirmate:

1. Driverul actualizează semnalul de referință când valoarea din dispozitiv se schimbă.
2. Semnalul notifică direct semnalele dependente și inputurile abonate.
3. Blocul primește valoarea printr-o interfață generică de set și decide ce face cu ea.
4. Blocul poate procesa imediat, păstra valoarea pentru o execuție ulterioară sau produce noi valori pe outputuri.
5. Un bloc Custom rămâne black-box pentru Runtime; Runtime-ul cunoaște contractul porturilor și API-ul de integrare, nu logica internă.

## Semnale și porturi

Un port de bloc este endpointul grafului, nu o copie independentă a semnalului sursă. La linkuire, fiecare `Source@Ref` devine o relație rezolvată între output și input. Pentru un input cu mai multe surse, blocul primește evenimente din fiecare sursă și aplică propria regulă de agregare.

**NEDECIS:** API-ul trebuie să identifice sursa evenimentului, nu doar valoarea, dacă agregarea depinde de origine. Semnătura exactă, timestamp-ul, calitatea valorii și identitatea sursei fac parte din contractul Runtime ce trebuie specificat.

## Secvența de pornire

```mermaid
sequenceDiagram
    participant R as Runtime
    participant P as Project Loader
    participant D as Dependency Resolver
    participant L as Library Manager
    participant C as Configurator
    participant N as Native Loader
    participant G as Graph Binder
    participant U as UI / Diagnostics

    R->>P: Deschide și validează Project.xml
    P-->>R: Model + identități + erori structurale
    R->>D: Scanează blocuri, drivere și protocoale necesare
    D->>L: Verifică pachetele din Library
    alt dependență lipsă
        L->>C: Solicită pachetul compatibil
        C-->>L: Pachet + metadate
        L->>L: Instalează și verifică
    end
    R->>N: Încarcă bibliotecile Custom
    N-->>R: Fabrice și contracte de blocuri
    R->>G: Instanțiază și leagă semnalele / porturile
    G-->>R: Graf rezolvat sau listă de erori
    R->>R: Pornește driverele și execuția
    R->>U: Publică interfața și fluxul de diagnosticare
```

Ordinea generală este **CONFIRMATĂ**. Validările, tranzacția de activare și comportamentul la erori sunt **PROPUSE**.

## Frontiera dintre încărcare și execuție

| Etapă | Operații permise |
| --- | --- |
| Încărcare | Parsare XML, rezolvare `IUuid`, căutare biblioteci, validare, alocare și înregistrare callback-uri |
| Pornire | Instanțiere, inițializare drivere, activare graf și publicare UI |
| Execuție | SetValue, callback-uri directe, procesare blocuri, IO și diagnosticare |
| Oprire / înlocuire | Oprire controlată, dezabonare, descărcare și curățare resurse |

În fluxul cald nu se fac căutări după titlu sau `IUuid`, nu se citește XML-ul și nu se descarcă biblioteci. Acestea sunt operații de configurare, nu de propagare.

## Cicluri și propagare

Ciclurile sunt permise în modelul proiectului. Runtime-ul trebuie însă să garanteze terminarea propagării pentru o schimbare și să evite recursivitatea nelimitată.

**NEDECIS:** strategia anti-recursivitate. Opțiunile de analizat sunt coadă de evenimente cu limită și identitate de ciclă, procesare pe iterații/scan cycle, detecția reintrării și reguli specifice pentru feedback. Alegerea influențează toate blocurile și nu trebuie lăsată fiecărei biblioteci.

## Planificare și thread-uri

**NEDECIS:**

- care drivere sunt polling, orientate pe eveniment sau ambele;
- dacă callback-urile rulează pe thread-ul producătorului sau pe un executor comun;
- cum sunt serializate accesele la starea unui bloc;
- cum sunt reprezentate taskurile periodice și ce se întâmplă la întârziere;
- cum se tratează backpressure-ul pentru IO și diagnosticare.

Până la decizie, niciun contract de bibliotecă nu trebuie să presupună implicit că toate callback-urile sunt single-thread.

## Persistență și reîncărcare

**NEDECIS:** ce valori sunt retentive, unde se salvează starea, cum se face recover după restart și dacă proiectul se reîncarcă la cald. Prima variantă sigură propusă este activarea unui proiect nou numai după validarea completă și într-un punct controlat de oprire/repornire.

## Erori și stări de funcționare

**PROPUS:** Runtime-ul are stări explicite `Empty`, `Loading`, `Resolving`, `Ready`, `Running`, `Degraded`, `Faulted` și `Stopping`. O bibliotecă lipsă sau un endpoint invalid nu trebuie prezentat ca pornire reușită. Starea, erorile de dependență și erorile de linkuire sunt disponibile în diagnosticare.

**NEDECIS:** dacă un proiect cu erori locale poate porni parțial sau dacă activarea este strict atomică.

## Contracte ce trebuie specificate înainte de implementare

1. Signal API: valoare, tip, calitate, timestamp și sursă.
2. Block ABI/API: creare, configurare, notificare input, execuție amânată și distrugere.
3. Scheduler și reguli de thread-safety.
4. Propagare în cicluri și tratarea buclelor necontrolate.
5. Politica de erori la încărcare și activare.
6. Persistența valorilor și managementul versiunilor de proiect.

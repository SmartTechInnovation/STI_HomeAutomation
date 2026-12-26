# 06. Comunicație, administrare și diagnosticare

- **Stare:** CONFIRMAT pentru fluxurile principale; protocoalele și mecanismele de securitate sunt NEDECISE
- **Principiu:** discovery, SSH, Runtime, UI și Cloud sunt canale distincte

## Canale și niveluri de încredere

| Canal | Scop | Autentificare / protecție |
| --- | --- | --- |
| Broadcast local | Găsirea controllerelor | Nu oferă încredere sau autentificare |
| Configurator ↔ Runtime | Proiect, biblioteci, semnale, IO și diagnosticare | Canal criptat și autentificare confirmate; mecanism NEDECIS |
| SSH | Flash și instalare Runtime | Username + parolă la conectare; opțiuni ulterioare NEDECISE |
| Runtime ↔ web/mobile | UI generat și date live | Criptare și autorizare necesare; mecanism NEDECIS |
| Cloud ↔ Configurator / Runtime | Cont, proiecte și tunel remote | Etapă viitoare; identitate și VPN NEDECISE |

Un răspuns la broadcast nu este dovada că un controller este legitim și nu înlocuiește autentificarea Runtime.

## Search Local Network

```mermaid
sequenceDiagram
    participant C as Configurator
    participant N as Rețea locală
    participant R as Controllere

    C->>N: Datagramă broadcast specifică STIx
    R-->>C: Răspuns de descoperire
    C->>C: Afișează și deduplică rezultatele
    C->>R: Connect la adresa selectată
    alt Runtime disponibil
        R-->>C: Cerere autentificare
        C->>R: Username + parolă pe canal criptat
        R-->>C: Sesiune autorizată
    else Runtime indisponibil
        C->>C: Oferă diagnostic / instalare prin SSH
    end
```

Conținutul datagramei și al răspunsului este **NEDECIS**. **PROPUS:** răspunsul conține identificator de controller, versiune de protocol, stare și endpoint, fără secrete sau date sensibile.

## My Controllers

Configuratorul salvează controllerele folosite. **PROPUS:** o intrare conține identificator stabil, nume, adrese cunoscute, port, informații publice despre platformă și ultima stare de conectare.

Parolele, cheile private și tokenurile nu sunt salvate în `Project.xml` sau în text clar în lista de controllere. Locul de stocare și integrarea cu keychain/credential vault sunt **NEDECISE**.

## Conectare și sesiune Runtime

Fluxul confirmat este: utilizatorul introduce adresa, Configuratorul încearcă conexiunea, verifică dacă Runtime-ul răspunde și apoi cere autentificarea. Comunicația este criptată.

**PROPUS:** după autentificare se negociază versiunea protocolului și capabilitățile. Sesiunea primește drepturi minime, expirare și posibilitate de revocare. Configuratorul nu presupune că instalarea Runtime este echivalentă cu un Runtime pornit.

**NEDECIS:** TLS, mTLS sau alt transport, formatul certificatelor, enrollment-ul primei conexiuni, gestiunea utilizatorilor și rolurile.

## Flash Runtime prin SSH

```mermaid
sequenceDiagram
    participant U as Instalator
    participant C as Configurator
    participant S as SSH controller
    participant R as Runtime

    U->>C: Apasă Flash Runtime
    C->>U: Dialog IP:port + username
    U->>C: Connect
    C->>S: Deschide conexiunea SSH
    S-->>U: Solicită parola dacă autentificarea o cere
    U->>C: Introduce parola
    C->>S: Autentificare și deschidere consolă
    C->>S: Trimite comenzile de instalare
    S-->>C: Output și cod de finalizare
    C->>R: Verifică ulterior disponibilitatea Runtime
```

Dialogul, parola și consola sunt **CONFIRMATE**. Pachetul instalat, comenzile, verificarea semnăturii, upgrade/downgrade și rollback sunt **NEDECISE**.

Reguli propuse:

- parola nu este jurnalizată și nu este inclusă în proiect;
- comenzile și rezultatele sunt vizibile în consolă;
- instalarea are o versiune țintă clară și un rezultat verificabil;
- eșecul nu este prezentat ca instalare reușită;
- aceeași operație nu este executată de două ori fără confirmare.

## Model de diagnosticare

Diagnosticarea este bidirecțională și nu oprește execuția normală.

| Domeniu | Citire / vizualizare | Modificare / comandă |
| --- | --- | --- |
| Semnale | Valoare, calitate, timestamp, stare link | Set/force numai cu autorizare și reguli clare |
| Blocuri | Stare instanță, erori, dependențe | Comenzi specifice expuse de bloc |
| Interfețe | Stare conexiune, configurație publică, contoare | Reconnect sau comenzi permise |
| IO și comunicație | Flux RX/TX, telegrame, polling, erori | Control diagnostic limitat |
| Runtime | Versiune, stare, resurse, biblioteci | Operații administrative autorizate |
| Loguri | Evenimente și filtrare | Nivel de logare, dacă este permis |

**PROPUS:** evenimentele de diagnosticare au timestamp, sursă, severitate și un correlation id unde există un lanț cauzal. Stream-ul folosește snapshot + evenimente și are reconnect/resync.

## Modificarea semnalelor

**CONFIRMAT:** după încărcarea proiectului, semnalele pot fi primite și modificate de Configurator.

**NEDECIS:** diferența dintre set temporar, override, force și scriere către device; durata override-ului; rezolvarea conflictului cu driverul; drepturile necesare și persistența după reconnect.

**PROPUS:** orice modificare de diagnosticare este vizibilă, auditată și reversibilă. O valoare forțată nu este prezentată ca valoare reală citită din device.

## Protejarea fluxului de execuție

Stream-ul de diagnosticare este separat logic de callback-urile critice. **PROPUS:** are rate limiting, dimensiuni maxime de mesaje, cozi limitate și backpressure. Încetinirea unui client nu poate bloca driverele sau execuția blocurilor.

Transportul exact, serializarea, compresia și frecvența eșantionării sunt **NEDECISE**.

## Cloud — etapă viitoare

```mermaid
flowchart LR
    Config[Configurator\ncont instalator] <-->|Proiecte și administrare| Cloud[STIx Cloud]
    Config <-->|Tunel remote| Cloud
    Cloud <-->|Tunel VPN| Runtime[Runtime remote]
```

Direcția confirmată include cont de instalator, salvarea proiectelor și conectarea la device-uri remote printr-un tunel VPN între Configurator și Runtime, intermediat de serverul Cloud.

**NEDECIS:** tehnologia VPN, topologia tunelului, autorizarea per device, stocarea proiectelor, criptarea la repaus, proprietarul cheilor, auditul și comportamentul offline.

Funcționarea locală nu depinde de Cloud. Cloud-ul nu trebuie folosit pentru a ocoli autentificarea și autorizarea Runtime-ului.

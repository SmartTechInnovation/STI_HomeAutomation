# STIx Product Architecture Blueprint — design

- **Data:** 2026-12-19
- **Stare:** aprobat în conversație; așteaptă revizuirea specificației scrise
- **Domeniu:** întregul ecosistem STIx, cu delimitarea MVP și a etapelor viitoare
- **Rezultat:** Product Blueprint + System Design + Software Architecture + vizualizare HTML

## 1. Problema pe care o rezolvăm

Documentația curentă conține informații utile despre cerințe și module, dar este organizată predominant în jurul aplicațiilor și regulilor de dezvoltare. Nu oferă încă o hartă suficient de clară a produsului, a domeniilor, a fluxurilor complete și a relației dintre o cerință și componenta care o implementează.

Noua arhitectură trebuie să permită răspunsuri directe la întrebările:

1. Ce produs construim și ce capabilități are?
2. Din ce domenii și sisteme este format?
3. Cum circulă datele și comenzile prin întregul produs?
4. Ce piesă este responsabilă pentru fiecare pas?
5. Ce contracte trebuie respectate între piese?
6. Ce există, ce este în dezvoltare și ce este planificat?
7. Unde se implementează și cum se testează fiecare parte?

## 2. Abordare aprobată

Folosim **Product Blueprint + C4**, completat cu fluxuri end-to-end, contracte, deployment, securitate, calitate și trasabilitate.

Ordinea de descompunere este:

**Produs → domenii → containere → componente → implementare**

Nu organizăm documentația principală ca o simplă înșiruire de aplicații. Configuratorul și Runtime-ul sunt containere care găzduiesc capabilități ale domeniilor de produs.

Sursele actuale rămân dovada implementării existente. Arhitectura-țintă nu va fi prezentată ca funcționalitate deja realizată.

## 3. Domeniile produsului

| ID | Domeniu | Responsabilitate principală | Materializare |
| --- | --- | --- | --- |
| P01 | Project Definition | `Project.xml`, identități, variabile, semnale, pagini, UI definition, versiuni și migrații | Contracte partajate |
| P02 | Engineering & Authoring | Creare și editare proiect, blocuri, graf, proprietăți, validare și previzualizare | Configurator |
| P03 | Automation Execution | Semnale, callback-uri, scheduler, instanțe de blocuri, cicluri și stare de execuție | Runtime |
| P04 | Device Integration | Interfețe, device-uri, drivere, protocoale, IO și mapări | Runtime și descriptori Configurator |
| P05 | Libraries & Extensibility | Legacy, Custom, manifest, catalog, compatibilitate, instalare și distribuție | Configurator, Runtime, controller |
| P06 | Visualization Experience | Generare UI, carduri, web, mobile, comenzi și sincronizare live | Runtime și clienți web/mobile |
| P07 | Controller Lifecycle | Discovery, My Controllers, flash, SSH, instalare, update și health | Configurator și controller |
| P08 | Diagnostics & Operations | Semnale live, IO, telegrame, loguri, override și diagnostic local/remote | Configurator și Runtime |
| P09 | Identity, Cloud & Remote Access | Identități, drepturi, proiecte Cloud și conectivitate remote | Toate componentele și Cloud |

Contracte transversale:

- Project & Data Contracts;
- Security & Communication;
- Quality & Delivery.

Un element de lucru se urmărește prin domenii, nu doar prin fișier. Exemplu: conectarea unui output la un input traversează P02 → P01 → P03 → P08.

## 4. Niveluri de vizualizare

| Nivel | Conținut | Întrebare |
| --- | --- | --- |
| L0 — Product Map | Domenii și capabilități | Ce produs construim? |
| L1 — System Context | Actori, STIx, controller, device-uri și Cloud | Cu cine interacționează? |
| L2 — Container Architecture | Configurator, Runtime, Library, Web, Mobile, Cloud și protocoale | Din ce sisteme este compus? |
| L3 — Domain Components | Componente, responsabilități și contracte | Cum funcționează fiecare domeniu? |
| L4 — Implementation Map | Module și fișiere existente, numai unde este util | Unde se implementează? |

Vizualizări complementare obligatorii:

- arhitectura datelor și proprietarul fiecărei stări;
- trust boundaries și identități;
- deployment pe desktop, controller, LAN și Cloud;
- stările Runtime-ului și tranzițiile lor;
- starea de livrare a pieselor.

## 5. Fluxuri end-to-end

Fiecare flux conține: scop, actori, precondiții, pași numerotați, responsabil pentru fiecare pas, contracte, date, stări vizibile, erori, recuperare, diagnosticare, postcondiții și teste.

| ID | Flux | Rezultat principal |
| --- | --- | --- |
| F01 | Create Project | Proiect configurat, validat și salvat |
| F02 | Prepare Deployment | Proiect și dependențe compatibile pregătite pentru controller |
| F03 | Controller Provisioning | Runtime instalat și verificat prin SSH; controller salvat |
| F04 | Runtime Startup | Proiect încărcat, biblioteci linkuite, graf rezolvat și execuție pornită |
| F05 | Signal Propagation | Valoare propagată prin driver, semnal, callback-uri și blocuri |
| F06 | Visualization and Command | UI generat; comandă autorizată și stare actualizată pe client |
| F07 | Diagnostics | Snapshot, stream, inspectare, override autorizat și audit |
| F08 | Cloud Projects | Proiect salvat sau deschis din spațiul Cloud al instalatorului |
| F09 | Remote Engineering Access | Tunel Configurator ↔ Runtime pentru configurare și diagnosticare |
| F10 | Remote Visualization Access | Tunel Runtime ↔ Web/Mobile pentru controlul aplicației |

### 5.1 Cloud — regulă arhitecturală aprobată

Cloud are două funcții principale, independente:

1. **Remote Engineering:** tunel VPN între Configurator și Runtime.
2. **Remote Visualization:** tunel VPN între Runtime și vizualizarea web/mobile.

F09 și F10 au actori, drepturi, contracte, diagrame și teste separate. Nu sunt combinate într-un singur flux generic de acces remote.

Cloud Projects este o capabilitate secundară pentru salvarea proiectelor. Nu este fundamentul celor două tuneluri și nu înlocuiește autentificarea și autorizarea Runtime-ului. Funcționarea locală nu depinde de Cloud.

Topologia VPN, relay-ul, tehnologia, cheile, enrollment-ul și autorizarea fiecărui tunel rămân decizii de detaliu, marcate NEDECIS în blueprint.

## 6. Structura documentației

```text
docs/architecture/
├── README.md
├── 00-product/
│   ├── vision-and-requirements.md
│   ├── domain-map.md
│   └── glossary.md
├── 01-system-design/
│   ├── system-context.md
│   ├── containers.md
│   ├── deployment.md
│   ├── data-architecture.md
│   └── security-architecture.md
├── 02-domains/
│   ├── P01-project-definition/
│   ├── P02-engineering-authoring/
│   ├── P03-automation-execution/
│   ├── P04-device-integration/
│   ├── P05-libraries-extensibility/
│   ├── P06-visualization-experience/
│   ├── P07-controller-lifecycle/
│   ├── P08-diagnostics-operations/
│   └── P09-identity-cloud-remote/
├── 03-flows/
│   ├── F01-create-project.md
│   ├── F02-prepare-deployment.md
│   ├── F03-controller-provisioning.md
│   ├── F04-runtime-startup.md
│   ├── F05-signal-propagation.md
│   ├── F06-visualization-and-command.md
│   ├── F07-diagnostics.md
│   ├── F08-cloud-projects.md
│   ├── F09-remote-engineering-access.md
│   └── F10-remote-visualization-access.md
├── 04-decisions/
├── 05-delivery/
│   ├── roadmap.md
│   └── traceability.md
└── 90-current-implementation/
```

Fiecare domeniu conține: scop, capabilități, responsabilități și non-responsabilități, containere, componente, contracte, date, stări, erori, securitate, fluxuri asociate, teste și stare de livrare.

## 7. Identități și trasabilitate

Identificatori stabili:

- `P03` — domeniu;
- `P03.C04` — componentă;
- `F05.S03` — pas într-un flux;
- `FR-xxx` — cerință funcțională;
- `NFR-xxx` — cerință nefuncțională;
- `ADR-xxx` — decizie arhitecturală;
- `CT-xxx` — contract, dacă este necesară referințarea independentă.

Relația obligatorie este:

**Cerință → domeniu → componentă → flux → contract → test → etapă de livrare**

O cerință fără responsabil sau o componentă fără scop este semnalată în validarea documentației.

## 8. Statuturi separate

Nu amestecăm certitudinea arhitecturală cu progresul dezvoltării.

### Statut arhitectural

- **CONFIRMAT:** decis sau confirmat explicit;
- **PROPUS:** recomandare neaprobată;
- **NEDECIS:** necesită decizie;
- **INFERAT:** dedus din dovezi, neconfirmat explicit.

### Statut de livrare

- **EXISTENT:** dovedit în cod sau configurație;
- **ÎN LUCRU:** implementare începută, cu dovadă;
- **URMEAZĂ:** planificat pentru o etapă apropiată;
- **VIITOR:** direcție de produs, nu MVP;
- **BLOCAT:** depinde de o decizie sau alt livrabil.

O componentă poate fi, de exemplu, CONFIRMATĂ și VIITOARE, fără contradicție.

## 9. Vizualizarea HTML

Pagina principală devine harta interactivă a produsului, nu o simplă pagină de citire.

Navigație principală:

- Product;
- System Design;
- Domains;
- Flows;
- Delivery;
- Decisions;
- Current Implementation.

Pentru o piesă selectată, vizualizarea afișează: scop, responsabil, capabilități, relații, fluxuri, contracte, statut arhitectural, statut de livrare și documente sursă.

Filtre minime:

- MVP / viitor;
- existent / țintă;
- domeniu;
- căutare după nume sau identificator.

Markdown rămâne sursa de adevăr. HTML-ul încarcă documentele și metadatele necesare fără a crea o a doua copie manual sincronizată.

## 10. Migrarea conținutului actual

| Conținut actual | Destinație |
| --- | --- |
| Cerințe și scop | `00-product/vision-and-requirements.md` |
| Module și observații din cod | `90-current-implementation/` |
| `Project.xml`, identități și conexiuni | P01 și fluxurile asociate |
| Semnale, callback-uri, scheduler și cicluri | P03 |
| Interfețe, drivere și IO | P04 |
| Legacy, Custom și Library Manager | P05 |
| UI, carduri și clienți | P06 |
| Discovery, My Controllers, SSH și flash | P07 |
| Semnale live, IO, loguri și override | P08 |
| Cont, Cloud Projects și cele două tuneluri | P09, F08, F09 și F10 |
| Transport și criptare | Security Architecture și contractele domeniilor |
| Decizii și riscuri | ADR-uri, registru de risc și Delivery |

Documentația veche nu este ștearsă înainte ca noua structură să fie completă, verificată și să păstreze toate deciziile confirmate.

## 11. Ordinea construcției

1. Product Blueprint: actori, cerințe, domenii, capabilități, MVP și viitor.
2. System Design: C4 L1/L2, deployment, date și trust boundaries.
3. Fluxuri F01–F10, inclusiv cele două tuneluri independente.
4. Domain Design: componente, contracte, stări, erori și teste pentru P01–P09.
5. Delivery Map: implementare existentă, etape și blocaje.
6. Vizualizare HTML: hartă interactivă și navigare progresivă.

Roadmap-ul de implementare a produsului va fi derivat din dependențele documentate; această specificație nu fixează un calendar.

## 12. Validare și finalizare

Transformarea este completă când:

1. Fiecare domeniu P01–P09 are scop, capabilități, responsabil și componente.
2. Fiecare flux F01–F10 are pași, contracte, erori și teste.
3. F09 și F10 sunt reprezentate ca tuneluri distincte.
4. Fiecare componentă are statut arhitectural și statut de livrare separate.
5. Fiecare cerință este legată de cel puțin un domeniu și un test sau criteriu de acceptare.
6. Toate containerele și canalele apar în System Context și Container Architecture.
7. MVP și funcțiile viitoare sunt distincte vizual.
8. Legăturile Markdown și identificatorii referențiați sunt valide.
9. Diagramele și textul nu se contrazic.
10. Build-ul vizualizării trece, iar navigarea, diagramele, căutarea, filtrele și afișarea mobilă sunt verificate.

## 13. În afara acestei etape

Această etapă nu include:

- implementarea Runtime, Cloud sau aplicațiilor mobile;
- alegerea finală a tehnologiei VPN sau a protocolului Runtime;
- definirea ABI-ului Custom fără deciziile sale prealabile;
- modificarea funcțională a Configuratorului;
- calendarul și estimările de dezvoltare.

Acestea vor fi tratate prin specificații și planuri separate, după validarea blueprint-ului.

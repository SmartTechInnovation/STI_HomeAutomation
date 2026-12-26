# 05. Biblioteci și interfețe generate

- **Stare:** CONFIRMAT pentru Legacy, Custom și carduri `.js`; contractele de pachet și JS sunt NEDECISE
- **Domeniu:** blocuri, drivere, protocoale, UI web și UI mobil

## Tipuri de blocuri

| Aspect | Legacy | Custom |
| --- | --- | --- |
| Compilare | Odată cu Runtime-ul | Bibliotecă nativă separată |
| Încărcare | Disponibil prin Runtime | Linkuire dinamică la pornirea proiectului |
| Distribuție | Cu versiunea Runtime | Prin pachete și Library Manager |
| Vizibilitate Runtime | Poate folosi integrare internă | Black-box, numai prin API/ABI public |
| Descriptor Configurator | XML cu desen, intrări, ieșiri și proprietăți | Același principiu |
| Card UI | Componentă asociată blocului | Fișier `.js` asociat pachetului; mediu NEDECIS |

Separarea Legacy/Custom nu schimbă modelul conexiunilor din `Project.xml`.

## Conținut conceptual al unui pachet

**PROPUS:** fiecare pachet are un manifest și o structură versionată, de forma:

```text
<library-id>/
├── manifest.xml
├── configurator/
│   └── block.xml
├── runtime/
│   └── <platform>/<library-binary>
├── ui/
│   └── card.js
├── assets/
└── migrations/
```

Aceasta este o propunere de structură, nu o decizie aprobată și nu descrie fișiere existente. Driverele și protocoalele pot avea alte componente, dar folosesc același cadru de identitate, versiune și compatibilitate.

## Manifestul

**PROPUS:** manifestul declară cel puțin:

- identificator stabil, nume și versiune;
- tip: bloc, driver, protocol sau pachet combinat;
- versiunea schemei descriptorului;
- platformă, arhitectură și versiune ABI/API compatibilă;
- dependențe și conflicte;
- fișiere și amprente criptografice;
- componenta UI și permisiunile necesare;
- informații despre migrații și licență.

**NEDECIS:** formatul manifestului, politica semver, semnarea editorului, depozitul remote și strategia de actualizare.

## Fluxul Library Manager

```mermaid
flowchart LR
    Project[Project.xml] --> Scan[Scanare dependențe]
    Scan --> Local{Există în Library?}
    Local -->|Da, compatibil| Verify[Verificare pachet]
    Local -->|Nu| Config[Configurator / catalog]
    Config --> Download[Descărcare sau import]
    Download --> Verify
    Verify --> Load[Instalare / linkuire]
    Verify -->|Incompatibil sau corupt| Error[Eroare de dependență]
```

Library Manager există conceptual în ambele aplicații:

- **Configurator:** catalog, descărcare, instalare locală, actualizare și furnizare către controller.
- **Runtime/controller:** inventar, verificare, import, activare, dezactivare și ștergere controlată.

Transferul de la Configurator este necesar când o dependență lipsește pe controller. Dacă Configuratorul nu este disponibil, comportamentul este **NEDECIS**; proiectul nu poate fi declarat pornit complet cu dependențe nerezolvate.

## Contractul bibliotecilor Custom

Biblioteca Custom este un black-box, dar nu este izolată prin simpla încărcare a unui `.so`. Un defect nativ poate afecta întregul proces Runtime.

**PROPUS:** Runtime-ul interacționează numai printr-o interfață versionată care acoperă crearea/distrugerea instanței, configurarea, porturile, callback-urile, ciclul de viață și raportarea erorilor. Biblioteca nu accesează direct XML-ul sau obiecte private Runtime.

**NEDECIS:** ABI C stabil sau API C++ cu toolchain strict, versiunea minimă Runtime, izolarea proceselor pentru cod nesigur și politica pentru blocarea unui callback.

## Generarea interfeței

Interfața web și cea mobilă sunt generate din configurația proiectului și din capabilitățile blocurilor. Un bloc care suportă UI furnizează un card și primește date numai prin API-ul expus de Runtime.

```mermaid
flowchart LR
    Project[Configurație proiect] --> Model[Model UI generat]
    Libraries[Descriptori + card.js] --> Model
    Model --> Web[Client web]
    Model --> Mobile[Client Android / iOS]
    Runtime[Runtime Signal API] <-->|Valori și comenzi| Web
    Runtime <-->|Valori și comenzi| Mobile
```

Runtime-ul furnizează interfața web a controllerului și transmite configurația actualizată către aplicațiile mobile. Clienții nu citesc direct fișierele din `Library` și nu comunică direct cu driverele.

## Contractul cardului `.js`

Utilizarea unui fișier `.js` este **CONFIRMATĂ ca direcție**, dar mediul de execuție este **NEDECIS**. Trebuie aleasă o singură strategie care funcționează pe web și mobile, fără ca cardul să obțină privilegii implicite asupra sistemului.

Opțiuni de analizat:

| Variantă | Avantaj | Cost / risc |
| --- | --- | --- |
| Componente declarative, `.js` doar pentru comportament | UI consistent și ușor de validat | Necesită un API bine proiectat |
| Web Component în browser și container compatibil mobil | Reutilizare ridicată | Izolare și integrare mobilă complexe |
| JS într-un sandbox cu API de host | Separare clară a privilegiilor | Runtime JS și comunicare suplimentare |

**PROPUS:** cardul declară versiunea API-ului UI, porturile/semnalele folosite, proprietățile configurabile și permisiunile. Runtime-ul sau host-ul UI expune doar operații de citire, abonare și comandă autorizată.

## Actualizarea UI și fluxul live

**CONFIRMAT:** clientul primește interfața dacă aceasta a fost modificată și apoi fluxul de date este pornit.

**PROPUS:** configurația UI are o revizie; clientul trimite revizia cunoscută și descarcă numai ce s-a schimbat. Conexiunea live suportă snapshot inițial, actualizări incrementale, reconnect și resincronizare.

**NEDECIS:** tehnologia transportului, formatul mesajelor, cache-ul pe mobil, lucrul offline și semnarea cardurilor.

## Reguli de securitate și calitate

1. Un card nu primește acces generic la fișiere, SSH, drivere sau apeluri native.
2. Comenzile din UI sunt validate și autorizate de Runtime, nu doar de client.
3. Un pachet incompatibil nu este linkuit.
4. Actualizarea unei biblioteci nu schimbă silențios schema instanțelor existente.
5. O eroare de card nu trebuie să oprească logica de automatizare.
6. UI-ul nu este sursa de adevăr pentru valori; valorile canonice aparțin Runtime-ului.
7. Instalarea și ștergerea pachetelor sunt auditate și reversibile acolo unde este posibil.

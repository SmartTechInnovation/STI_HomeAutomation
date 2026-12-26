# 01. Arhitectura sistemului

- **Stare:** CONFIRMAT pentru containerele principale; PROPUS pentru limitele interne
- **Surse:** cod Configurator inspectat; cerințe explicite ale proprietarului

## Scop și actori

STIx acoperă ciclul unui proiect de automatizare: configurare, programare vizuală, documentație, deployment, execuție, interfață utilizator și diagnosticare.

| Actor / sistem | Rol |
| --- | --- |
| Instalator | Creează proiecte, biblioteci și configurații; instalează și diagnostichează controllerul. |
| Utilizator final | Folosește interfața web sau mobilă generată din proiect. |
| Configurator | Aplicația desktop de authoring și administrare. **EXISTENT** |
| Runtime | Aplicația Linux care execută proiectul. **CONFIRMAT, neimplementat în sursele furnizate** |
| Controller / PC Linux | Gazdă pentru Runtime, drivere, biblioteci și serverul web. **CONFIRMAT** |
| Web / mobil | Clienți ai interfeței și fluxului live de date. **CONFIRMAT** |
| Cloud | Conturi, proiecte și conectare remote prin VPN într-o etapă viitoare. **CONFIRMAT ca direcție** |

## Limitele sistemului

### În interiorul platformei STIx

- Configuratorul și documentele sale de proiect.
- Runtime-ul și contractele sale de execuție.
- Formatul proiectului și identitățile partajate.
- Pachetele de blocuri, drivere, protocoale și componente UI.
- Protocolul Configurator ↔ Runtime.
- API-ul UI ↔ Runtime.
- Cloud-ul STIx, într-o etapă ulterioară.

### În afara limitelor actuale

- Sistemul de operare și serviciul SSH al controllerului.
- Echipamentele și magistralele fizice controlate prin drivere.
- Aplicațiile web/mobile ca produse independente; ele consumă interfața generată de STIx.
- Servicii terțe de stocare, VPN sau identitate, dacă vor fi alese ulterior. **NEDECIS**

## Vedere de containere

```mermaid
flowchart LR
    Installer[Instalator]
    User[Utilizator final]

    subgraph STIx[Platforma STIx]
        Config[STIx Configurator\nDesktop C++ / Qt / QML]
        Runtime[STIx Runtime\nLinux controller sau PC]
        Libraries[(Library\nBlocuri, drivere, UI)]
        Cloud[STIx Cloud\nEtapa viitoare]
    end

    Devices[Interfețe și device-uri]
    Browser[Browser web]
    Mobile[Aplicație Android / iOS]
    SSH[Serviciu SSH controller]

    Installer -->|Editează și administrează| Config
    Config -->|Project.xml + pachete| Runtime
    Config <-->|Semnale, IO, logs\nCanal criptat| Runtime
    Config -->|Instalare Runtime| SSH
    Config <-->|Descarcă / distribuie| Libraries
    Runtime -->|Încarcă| Libraries
    Runtime <-->|IO și protocoale| Devices
    Runtime -->|Interfață generată + date live| Browser
    Runtime -->|Interfață generată + date live| Mobile
    User --> Browser
    User --> Mobile
    Config <-.->|Proiecte și acces remote| Cloud
    Runtime <-.->|Tunel VPN| Cloud
```

Liniile continue reprezintă fluxuri confirmate ca direcție. Detaliile protocolului și ale implementării Cloud rămân deschise.

## Separarea responsabilităților

| Responsabilitate | Configurator | Runtime |
| --- | --- | --- |
| Editare proiect și proprietăți | Da | Nu |
| Editare graf și conexiuni | Da | Nu |
| Validare structurală XML | Da | Da, la încărcare |
| Parsare repetată în timpul execuției | Nu se aplică | Nu; referințele se rezolvă la pornire |
| Execuție blocuri și drivere | Nu | Da |
| Compilare / furnizare biblioteci | Management și distribuție | Încărcare Legacy / Custom |
| Interfață web/mobile | Previzualizare și authoring | Generare și furnizare către clienți |
| Diagnosticare | Client de vizualizare și control | Server de semnale, IO și loguri |
| Instalare Runtime | Client SSH și consolă | Ținta instalării |

## Canale de comunicație

| Canal | Scop | Stare |
| --- | --- | --- |
| Broadcast local | Descoperirea controllerelor | CONFIRMAT; datagramă specifică NEDECISĂ |
| Configurator ↔ Runtime | Proiecte, semnale, diagnosticare, biblioteci | CONFIRMAT; protocol NEDECIS |
| SSH | Instalarea și actualizarea Runtime-ului | CONFIRMAT |
| Runtime ↔ web/mobile | Interfață și flux live de date | CONFIRMAT; tehnologie NEDECISĂ |
| Configurator / Runtime ↔ Cloud | Proiecte, conturi și acces remote | CONFIRMAT ca direcție viitoare |

## Reguli de frontieră

1. Configuratorul nu execută logica proiectului.
2. Runtime-ul nu depinde de interfața QML a Configuratorului.
3. `Project.xml` este descrierea portabilă a comportamentului, nu un binar de platformă.
4. Cardurile UI nu accesează direct driverele sau bibliotecile native.
5. Discovery, Runtime și SSH sunt canale separate, cu niveluri de încredere diferite.
6. Cloud-ul nu este o dependență pentru funcționarea locală a proiectului.

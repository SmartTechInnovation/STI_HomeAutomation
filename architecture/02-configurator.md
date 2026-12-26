# 02. STIx Configurator

- **Stare:** EXISTENT pentru modulele C++/QML; CONFIRMAT pentru extensiile-țintă
- **Dovezi:** `CMakeLists.txt`, `src/`, `resources/qml/`, `templates/`

## Responsabilitate

Configuratorul este unealta instalatorului pentru authoring și administrare. Aplicația actuală este desktop, C++17 și Qt 6/QML, cu o arhitectură în care documentul XML este central, iar view-urile QML primesc modele din C++.

## Harta modulelor existente

| Modul | Responsabilitate observată | Stare |
| --- | --- | --- |
| `Application_class` | Configurație aplicație, limbă, directoare și inițializare manageri | EXISTENT |
| `ProjectManager_class` | Proiecte recente, taburi, proiect activ, open/save/close | EXISTENT |
| `Project_class` | Document, identități, proprietăți, pagini, Undo/Redo | EXISTENT |
| `XmlNode_class` | Arbore XML, atribute, citire/scriere și păstrarea elementelor | EXISTENT |
| `ProjectTree_class` | Model Qt pentru arborele proiectului | EXISTENT |
| `Page_class` | Modele de blocuri și semnale pentru o pagină | EXISTENT; conexiunile sunt neimplementate |
| `SchemaManager_class` | Tipuri de noduri, proprietăți, copii și secțiuni din descriptori | EXISTENT |
| `BlockManager_class` | Categorii și tipuri de blocuri din descriptori XML | EXISTENT |
| `DataTypes_class` | Culori și reguli inițiale de compatibilitate a tipurilor | EXISTENT |
| `Logger_class` | Log zilnic, handler Qt și notificări către QML | EXISTENT |
| QML Home / Editor | Proiecte recente, taburi, arbore, proprietăți, pagini și canvas | EXISTENT |

## Fluxul actual de authoring

```mermaid
flowchart LR
    QML[View-uri QML] -->|Comenzi Q_INVOKABLE| PM[ProjectManager]
    PM --> Project[Project]
    Project --> XML[XmlNode]
    XML --> File[Project.xml]
    Schema[SchemaManager] -->|Tipuri și proprietăți| Project
    Blocks[BlockManager] -->|Tipuri de blocuri| Project
    Project --> Tree[ProjectTree]
    Project --> Page[Page]
    Tree --> QML
    Page --> QML
```

## Responsabilități-țintă

Pe lângă funcțiile existente, Configuratorul va include:

- **Editor de conexiuni:** graf output → input, multisursă și Undo/Redo. **CONFIRMAT și specificat separat**
- **Library Manager:** descărcare, instalare, actualizare și distribuire de blocuri, drivere și protocoale. **CONFIRMAT**
- **My Controllers:** salvarea controllerelor utilizate și a datelor de identificare. **CONFIRMAT**
- **Discovery:** căutarea controllerelor prin broadcast specific. **CONFIRMAT**
- **Runtime client:** conectare, autentificare, transfer și diagnosticare printr-un canal criptat. **CONFIRMAT**
- **Provisioning:** instalarea Runtime-ului prin SSH, cu conectare, parolă și consolă. **CONFIRMAT**
- **Cloud client:** cont de instalator, proiecte și acces remote într-o etapă viitoare. **CONFIRMAT ca direcție**

## Reguli de arhitectură pentru dezvoltare

1. QML nu modifică direct fișierele sau arborele XML; folosește comenzile C++.
2. Toate modificările editabile ale documentului trec prin Undo/Redo.
3. Modelele QML sunt derivate din document, nu copii independente ale stării.
4. `Uuid` identifică tipul, `IUuid` identifică instanța.
5. Descriptorii descriu structura blocurilor și nodurilor; Configuratorul nu trebuie să cunoască implementarea nativă a fiecărui bloc.
6. Datele generice ale proiectului sunt separate de datele locale despre controllere și de credențiale.
7. Componentele de rețea, SSH și Cloud nu trebuie introduse în `XmlNode_class` sau view-urile QML.

## Constatări din implementarea curentă

### Fluxul de conectare lipsește

- **Dovadă:** `Page_class::connections()` returnează o listă goală; handlerele porturilor din `Page.qml` sunt goale.
- **Impact:** programarea vizuală nu poate fi finalizată și salvată ca graf executabil.
- **Severitate:** High pentru fluxul principal, nu o afirmație despre stabilitatea aplicației.
- **Încredere:** Direct.
- **Direcție minimă:** implementarea specificației aprobate pentru editorul de conexiuni, fără redesign global.

### Identitatea vizuală a porturilor este fragilă

- **Dovadă:** semnalele QML transmit indexuri din delegate-i filtrați; `Port.qml` deține `connected` local.
- **Impact:** filtrarea poate asocia o acțiune altui port, iar starea vizuală poate diverge de XML.
- **Severitate:** Medium.
- **Încredere:** Direct.
- **Direcție minimă:** transmiterea `IUuid` și derivarea stării din document.

### Quality gate automat absent în sursele inspectate

- **Dovadă:** nu a fost găsită o suită de teste automate.
- **Impact:** modificările documentului, referințelor și Undo/Redo nu au o plasă de regresie vizibilă.
- **Severitate:** Medium.
- **Încredere:** Direct pentru copia inspectată; Verify first: da, dacă testele există în alt loc.
- **Direcție minimă:** teste Qt Test concentrate pe model și pe scenariile de conexiuni.

## Căi importante

- Punct de pornire: `src/App/main.cpp`
- Inițializare: `src/App/application.cpp`
- Document: `src/Components/Project/`
- Manageri: `src/Components/ProjectManager/`, `BlockManager/`, `SchemaManager/`
- Model XML: `src/Components/Document/`
- Editor QML: `resources/qml/Components/Pages/EditorPage/`
- Scheme și biblioteci: `templates/`

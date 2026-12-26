# 04. Modelul proiectului

- **Stare:** EXISTENT pentru documentul XML și identitățile din Configurator; CONFIRMAT pentru conexiuni
- **Sursă detaliată:** [Connection Editor Design](../superpowers/specs/2026-12-19-connection-editor-design.md)

## Principiu

`Project.xml` este descrierea portabilă a configurației și comportamentului. Nu conține binare specifice platformei, credențiale sau stare locală despre controllere. Configuratorul îl editează, Runtime-ul îl validează și îl transformă într-un graf rezolvat.

## Identități și referințe

| Concept | Rol | Regulă |
| --- | --- | --- |
| `Uuid` | Identifică un tip | Stabil pentru tipul de bloc, semnal sau nod |
| `IUuid` | Identifică o instanță | Unic în domeniul proiectului și stabil la salvare/reîncărcare |
| `Source@Ref` | Referă un output prin `IUuid` | Copil al unui `Input`; nu este identitate de tip |
| Titlu / nume | Prezentare pentru utilizator | Nu este folosit ca identitate de execuție |
| Index vizual | Poziție într-un delegate sau listă | Nu este trimis ca identitate și nu este persistat ca referință |

Porturile ascunse primesc tot `IUuid`; vizibilitatea nu schimbă identitatea.

## Conținutul proiectului

```mermaid
flowchart TB
    Project[Project.xml] --> Vars[Variabile și semnale]
    Project --> Ifaces[Interfețe și device-uri]
    Project --> Pages[Pagini]
    Project --> UI[Configurație interfață]
    Pages --> Blocks[Instanțe de blocuri]
    Pages --> Signals[Instanțe de semnale]
    Blocks --> Inputs[Inputuri]
    Blocks --> Outputs[Outputuri]
    Inputs --> Sources[Source Ref = output IUuid]
    Vars -. Referințe rezolvate la încărcare .-> Inputs
    Ifaces -. Mapări IO .-> Vars
```

Structura exactă a tuturor elementelor este guvernată de descriptori și de schemele proiectului. Diagrama arată relațiile arhitecturale, nu o schemă XML completă.

## Exemplu de conexiune

```xml
<BlockInstance IUuid="block-and-1" Type="And" Title="And">
    <Input IUuid="input-and-1-i1" ShortName="I1" Visible="true">
        <Source Ref="output-di-1"/>
        <Source Ref="output-clock-1-phc"/>
    </Input>
    <Output IUuid="output-and-1-o" ShortName="O" Visible="true"/>
</BlockInstance>
```

Identitatea relației este perechea `(inputIUuid, sourceOutputIUuid)`. Outputul nu stochează destinațiile; acestea se derivează din inputuri.

## Reguli aprobate pentru graf

1. Un output poate alimenta oricâte inputuri.
2. Un input poate primi oricâte outputuri distincte.
3. Blocul decide agregarea, compatibilitatea semantică și conversia tipurilor.
4. Ciclurile și feedback-ul în același bloc sunt permise.
5. Duplicatele exacte output → input sunt no-op în editor.
6. În prima implementare, endpointurile unei conexiuni directe sunt pe aceeași pagină.
7. O referință lipsă este păstrată și semnalată, nu ștearsă automat.
8. Ștergerea unui element elimină referințele active către porturile sale în aceeași tranzacție Undo.
9. Toate modificările din editor trec prin C++ și Undo/Redo.

Controlul propagării în cicluri este responsabilitatea Runtime-ului și rămâne **NEDECIS**.

## Validare pe niveluri

| Nivel | Exemple | Moment |
| --- | --- | --- |
| XML | Document citibil, structură și atribute | Configurator și Runtime |
| Identitate | `IUuid` lipsă sau duplicat, referință invalidă | Încărcare și editare |
| Graf | Direcție, endpointuri, pagină, duplicate | Editor și Runtime |
| Dependențe | Tip sau versiune de bibliotecă lipsă | Runtime / Library Manager |
| Semantic | Conversie și agregare multisursă | Bloc, cu raportare în diagnosticare |
| Deployment | Platformă și ABI compatibile | Configurator și Runtime |

**PROPUS:** raportarea erorilor folosește cod stabile, severitate, identitatea elementului și mesaj localizabil. O eroare de validare nu trebuie să distrugă nodul original din document.

## Versionare și compatibilitate

**PROPUS:** proiectul declară explicit versiunea formatului și dependențele de tipuri. Descriptorul unui bloc declară versiunea propriei scheme. Astfel, versiunea aplicației, versiunea formatului și versiunea bibliotecii nu sunt confundate.

**NEDECIS:**

- numele și forma câmpurilor de versiune;
- politica de migrație între versiuni;
- regulile semver pentru schimbări de porturi;
- compatibilitatea proiectelor între versiuni de Configurator și Runtime;
- formatul semnăturii/amprentei pentru integritatea proiectului.

Migrațiile trebuie să fie explicite, verificabile și să păstreze elementele necunoscute acolo unde contractul documentului permite.

## Ce nu aparține proiectului portabil

- parole Runtime, SSH sau Cloud;
- chei private și sesiuni;
- lista locală My Controllers;
- cache de biblioteci sau fișiere binare;
- loguri și istoric local de diagnosticare;
- starea volatilă a semnalelor în execuție.

**NEDECIS:** dacă un proiect poate include un identificator de controller țintă sau numai cerințe de platformă. Credențialele nu se includ în niciun caz.

## Fluxul unei modificări

```mermaid
sequenceDiagram
    participant Q as QML
    participant P as Project_class
    participant U as Undo Stack
    participant X as XmlNode
    participant V as Page / Tree Models

    Q->>P: Comandă cu IUuid-uri
    P->>P: Validare structurală
    alt duplicat sau comandă fără efect
        P-->>Q: No-op conform contractului
    else modificare validă
        P->>U: Comandă atomică / macro
        U->>X: Aplică modificarea
        X-->>V: Notifică schimbarea
        V-->>Q: Model actualizat
    end
```

## Criterii de calitate ale modelului

- Salvarea și reîncărcarea păstrează identitățile și conexiunile.
- Ștergerea, Undo și Redo restaurează același graf.
- QML nu deține o copie independentă a relațiilor.
- Referințele lipsă și elementele necunoscute nu sunt eliminate silențios.
- Runtime-ul rezolvă toate referințele înainte de pornirea fluxului cald.

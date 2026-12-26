# Editorul de conexiuni — design

- **Data:** 2026-12-19
- **Proiect:** STIx Configurator
- **Nivel arhitectural:** Focus Mode
- **Stare:** design aprobat în conversație; așteaptă revizuirea specificației scrise

## 1. Context

STIx Configurator este o aplicație desktop C++17 / Qt 6 / QML pentru crearea și modificarea proiectelor generice de automatizare. Un proiect are ca sursă centrală de adevăr fișierul `Project.xml`. Runtime-ul, dezvoltat separat, va interpreta ulterior graful de semnale, blocuri și conexiuni.

Editorul conține deja blocuri, semnale și porturi afișate pe pagini, dar fluxul de conectare nu este implementat:

- `Page_class::connections()` returnează momentan o listă goală;
- handlerele QML pentru apăsarea, tragerea și eliberarea porturilor sunt goale;
- `Port.qml` deține o stare locală `connected`, nelegată de document;
- semnalele QML transmit indexuri vizuale, care pot deveni incorecte după filtrarea porturilor;
- tokenul `Source` și atributul `Ref` sunt deja prevăzute pentru relația output → input.

Această specificație definește numai editorul de conexiuni din Configurator. Nu definește execuția callback-urilor din Runtime.

## 2. Scop

Prima implementare trebuie să permită:

- crearea unei conexiuni prin tragere între un output și un input;
- același gest și în direcția input → output;
- mai multe destinații pentru un output și mai multe surse pentru un input;
- afișarea conexiunilor și actualizarea lor la mutarea blocurilor;
- selectarea și ștergerea unei conexiuni;
- Undo/Redo pentru creare, ștergere și ștergerea în cascadă a referințelor;
- păstrarea și semnalarea referințelor lipsă;
- salvarea și reîncărcarea conexiunilor în `Project.xml`.

## 3. În afara scopului

Nu fac parte din această etapă:

- execuția grafului sau callback-urile Runtime;
- validarea semantică sau conversia tipurilor de către blocuri;
- puncte intermediare și rerutare manuală sau automată;
- mutarea directă a capătului unei conexiuni pe alt port;
- editarea simultană a mai multor conexiuni;
- Library Manager și importul dependențelor;
- comunicarea Configurator ↔ Runtime;
- conexiuni directe între pagini diferite.

Pentru înlocuirea unui capăt, utilizatorul șterge conexiunea și creează alta.

## 4. Decizii aprobate

| Subiect | Decizie |
|---|---|
| Cardinalitate | Un output are oricâte destinații; un input are oricâte surse. |
| Agregare | Fiecare bloc decide cum folosește valorile surselor. Editorul nu agregă valori. |
| Tipuri | Editorul nu respinge conexiunea pe baza tipului. Blocul decide validitatea semantică și conversia. |
| Cicluri | Sunt permise, inclusiv feedback în același bloc. Controlul propagării aparține specificației Runtime. |
| Persistare | Fiecare input conține câte un nod `Source` pentru fiecare output primit. |
| Duplicate | Aceeași pereche output → input poate exista o singură dată. |
| Identitate | Conexiunile referă `IUuid`-ul porturilor, nu titluri, indexuri vizuale sau poziții. |
| Pagini | În această etapă, conexiunea directă este permisă numai între porturi de pe aceeași pagină. |
| Surse lipsă | Sunt păstrate și semnalate; nu sunt șterse automat la încărcare sau salvare. |

## 5. Modelul documentului

O conexiune este o relație output port → input port, stocată în input:

```xml
<BlockInstance IUuid="block-and-1" Type="And" Title="And">
    <Input IUuid="input-and-1-i1" ShortName="I1" Visible="true">
        <Source Ref="output-di-1"/>
        <Source Ref="output-clock-1-phc"/>
    </Input>

    <Output IUuid="output-and-1-o"
            ShortName="O"
            Visible="true"/>
</BlockInstance>
```

`Source@Ref` conține `IUuid`-ul outputului. Nodul `Source` nu necesită propriul `IUuid`, deoarece identitatea relației este perechea `(inputIUuid, sourceOutputIUuid)`.

### Invariante

1. Fiecare port creat dintr-un șablon primește un `IUuid` stabil, inclusiv porturile ascunse.
2. Un nod `Source` există numai ca copil al unui `Input`.
3. `Source@Ref` indică un nod `Output` din același proiect.
4. În această etapă, outputul și inputul aparțin aceleiași pagini.
5. Un input nu conține de două ori aceeași valoare `Source@Ref`.
6. Ordinea nodurilor `Source` este păstrată; identitatea sursei este dată exclusiv de `Ref`.
7. Outputul nu stochează lista destinațiilor; aceasta se derivează din inputuri.
8. Lista vizuală de conexiuni este derivată din document și nu constituie o a doua sursă de adevăr.

Exemple:

```xml
<!-- Permis: surse diferite în același input -->
<Input IUuid="input-1">
    <Source Ref="output-A"/>
    <Source Ref="output-B"/>
</Input>

<!-- Invalid: aceeași sursă duplicată -->
<Input IUuid="input-2">
    <Source Ref="output-A"/>
    <Source Ref="output-A"/>
</Input>
```

Editorul nu creează duplicatul, iar validarea XML îl semnalează dacă fișierul a fost modificat manual.

## 6. Responsabilitățile componentelor

### `Project_class`

Este singurul serviciu care modifică relațiile din document. Expune către QML:

```cpp
Q_INVOKABLE bool cmdAddConnection(
    const QString &outputIUuid,
    const QString &inputIUuid);

Q_INVOKABLE bool cmdRemoveConnection(
    const QString &outputIUuid,
    const QString &inputIUuid);
```

`cmdAddConnection` returnează `true` dacă relația există după apel, inclusiv când era deja prezentă, și `false` pentru o comandă invalidă. `cmdRemoveConnection` returnează `true` numai dacă o relație existentă a fost eliminată; o relație absentă sau o comandă invalidă returnează `false` și nu modifică istoricul Undo.

La adăugare verifică:

- existența ambelor endpointuri;
- sursa este `Output`;
- destinația este `Input`;
- endpointurile aparțin aceluiași proiect și aceleiași pagini;
- relația nu există deja.

Nu verifică `DataType` și nu respinge ciclurile.

Comenzile folosesc `InsertNodeCmd` și `RemoveNodeCmd`, astfel încât documentul, semnalele către view-uri și istoricul Undo să rămână sincronizate.

### `Page_class`

Construiește modelul conexiunilor din inputurile paginii. Pentru fiecare relație furnizează informațiile necesare view-ului:

- `IUuid`-ul outputului și al inputului;
- nodurile părinte și coordonatele acestora;
- tipurile și culorile porturilor;
- starea referinței;
- informații pentru selecție și ștergere.

`connectionsChanged` este emis la inserarea sau eliminarea unui `Source`, la ștergerea elementelor implicate și la modificările care afectează reprezentarea relației.

### QML

QML are numai următoarele responsabilități:

- inițiază gestul de conectare;
- afișează linia temporară și evidențiază endpointurile;
- transmite `IUuid`-urile către comenzile C++;
- desenează modelul primit din `Page_class`;
- emite cereri de selecție și ștergere.

QML nu creează și nu șterge direct noduri XML și nu menține un graf independent.

Semnalele dintre `Port`, `Block`, `Signal` și `Page` transmit `IUuid`-ul portului. Indexul delegatei filtrate nu este o identitate validă.

## 7. Operații și tranzacții

### Adăugare

1. QML apelează `cmdAddConnection(outputIUuid, inputIUuid)`.
2. `Project_class` validează endpointurile.
3. Dacă relația există, rezultatul este no-op: nu se adaugă nod, comandă Undo sau stare modificată.
4. Altfel, este creat un nod `Source` prin `InsertNodeCmd`.
5. View-urile sunt notificate și linia temporară este eliminată.

### Ștergere

1. QML apelează `cmdRemoveConnection(outputIUuid, inputIUuid)`.
2. Este identificat nodul `Source` corespunzător din input.
3. Nodul este eliminat prin `RemoveNodeCmd`.
4. Undo și Redo restaurează, respectiv elimină, exact aceeași relație.

### Ștergerea unui bloc sau semnal

1. Sunt colectate `IUuid`-urile tuturor porturilor din subarborele eliminat.
2. Sunt găsite toate nodurile `Source` din document care referă aceste porturi.
3. Elementul și toate referințele sunt eliminate într-un singur macro `QUndoStack`.
4. O singură operație Undo restaurează elementul și toate relațiile.

Operația este atomică: dacă nu poate fi executată complet, documentul rămâne nemodificat.

## 8. Interacțiune vizuală

### Creare

1. Utilizatorul apasă un port și trage.
2. O linie temporară urmărește cursorul în coordonatele paginii.
3. Sunt evidențiate porturile din direcția opusă.
4. La eliberare peste un endpoint valid structural, QML apelează comanda C++.
5. La eliberare în alt loc sau la `Escape`, nu se modifică documentul.

### Reprezentare

- Fiecare pereche output → input are propria curbă.
- Curba este de tip Bezier și este recalculată la mutarea elementelor.
- Culoarea este derivată din tipul outputului.
- Hover și selecția evidențiază relația.
- `Delete` pe o relație selectată elimină numai nodul `Source` asociat.
- O sursă lipsă este afișată ca un segment scurt întrerupt lângă input, deoarece poziția outputului nu mai este cunoscută.
- O nouă tragere a aceleiași relații nu creează o comandă suplimentară.

### Vizibilitatea porturilor

`connected` este derivat din document, nu păstrat ca stare locală independentă în `Port.qml`.

Un port conectat rămâne vizibil. Ascunderea unui port conectat este blocată. Modificarea atributului `Visible` pentru un port neconectat se face prin `SetAttributeCmd`, pentru a participa la Undo/Redo.

## 9. Erori și cazuri limită

| Caz | Comportament |
|---|---|
| Endpoint inexistent | Comanda este respinsă și jurnalizată; documentul nu se modifică. |
| Direcție greșită | Comanda este respinsă; numai output → input este persistat. |
| Pagini diferite | Comanda este respinsă în această etapă. |
| Relație duplicată | No-op, fără Undo sau marcaj `modified`. |
| Referință lipsă la încărcare | Referința este păstrată, jurnalizată și afișată ca lipsă. |
| Port sau bloc șters | Referințele dependente sunt eliminate în același macro Undo. |
| XML cu elemente necunoscute | Elementele sunt păstrate la salvare conform comportamentului documentului. |
| Anularea gestului | Linia temporară dispare fără efect asupra documentului. |

## 10. Testare

### Teste automate C++ / Qt Test

1. Adăugarea unei relații creează nodul `Source` corect.
2. Un output alimentează mai multe inputuri.
3. Un input acceptă mai multe surse distincte.
4. Duplicarea relației nu modifică documentul sau istoricul Undo.
5. Tipurile diferite sunt acceptate.
6. Ciclurile și feedback-ul în același bloc sunt acceptate.
7. Direcția greșită, endpointul inexistent și paginile diferite sunt respinse.
8. Ștergerea, Undo și Redo restaurează exact relația.
9. Ștergerea unui bloc elimină toate referințele către porturile sale; Undo restaurează totul.
10. Salvarea și reîncărcarea păstrează conexiunile și identitățile.
11. Referințele lipsă și duplicatele din XML sunt raportate fără pierdere automată de date.
12. Un port conectat nu poate fi ascuns.

### Acceptare vizuală manuală

- tragere output → input și input → output;
- anulare prin `Escape` și eliberare în afara unui port;
- selecție și ștergere;
- Undo/Redo din interfață;
- mutarea blocurilor cu actualizarea curbelor;
- zoom și pan;
- porturi ascunse și liste filtrate;
- surse multiple și referințe lipsă.

## 11. Criterii de finalizare

Funcționalitatea este considerată completă când:

- toate testele automate de mai sus trec;
- fluxurile de acceptare vizuală sunt verificate;
- nu există o stare de conexiuni independentă în QML;
- toate modificările conexiunilor trec prin `Project_class` și Undo/Redo;
- un proiect salvat și reîncărcat păstrează relațiile și referințele lipsă;
- ștergerea unui element nu lasă referințe active către porturi eliminate;
- documentația nu afirmă că validarea tipurilor sau propagarea Runtime sunt implementate în această etapă.

## 12. Relația cu arhitectura Runtime

Formatul `Source` permite Runtime-ului să rezolve referințele la încărcare și să înregistreze callback-uri directe între obiecte. Editorul nu definește în această specificație:

- semnătura callback-urilor;
- ordinea propagării;
- strategia anti-recursivitate pentru cicluri;
- agregarea valorilor multisursă;
- conversiile și erorile semantice ale blocurilor.

Aceste reguli vor fi definite în specificația separată a nucleului Runtime, fără a schimba modelul XML aprobat aici.

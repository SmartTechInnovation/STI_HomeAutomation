# 07. Decizii, întrebări deschise și riscuri

- **Stare:** registru viu
- **Regulă:** o decizie nouă actualizează și documentul de domeniu, nu numai această listă

## Decizii confirmate

| ID | Decizie | Consecință |
| --- | --- | --- |
| D-001 | Sistemul are Configurator desktop și Runtime Linux separate. | Contracte clare, fără dependență Runtime de QML. |
| D-002 | `Project.xml` descrie configurația și comportamentul portabil. | Binarele și credențialele stau în afara proiectului. |
| D-003 | Referințele sunt rezolvate la încărcare; execuția folosește callback-uri directe. | Fără parsare/căutare de stringuri în hot path. |
| D-004 | Semnalul de referință deține valoarea și callback-urile. | Instanțele de semnal nu au valori independente. |
| D-005 | Blocul decide procesarea imediată sau amânată și propagarea. | API-ul trebuie să suporte ambele moduri. |
| D-006 | Legacy este compilat cu Runtime; Custom este bibliotecă dinamică black-box. | Este necesar un API/ABI public stabil pentru Custom. |
| D-007 | Dependențele sunt scanate la pornire și importate de la Configurator dacă lipsesc. | Library Manager și verificare compatibilitate sunt necesare. |
| D-008 | Semnalele, IO și comunicația sunt diagnosticabile; semnalele pot fi modificate. | Sunt necesare autorizare, stare de override și audit. |
| D-009 | Instalarea Runtime se face prin SSH cu dialog, parolă și consolă. | Provisioningul este separat de protocolul Runtime. |
| D-010 | Discovery folosește broadcast specific; controllerele pot fi salvate. | Discovery nu este autentificare. |
| D-011 | Comunicația Configurator ↔ Runtime este criptată și autentificată. | Trebuie definite enrollment, chei și sesiuni. |
| D-012 | UI web/mobil este generat din proiect și din resursele blocurilor. | Cardurile nu accesează direct driverele. |
| D-013 | Cardul blocului are un fișier `.js`; mediul rămâne deschis. | API-ul UI trebuie fixat înainte de ecosistemul de carduri. |
| D-014 | Cloud-ul va oferi cont, proiecte și acces remote prin VPN. | Nu este dependență pentru funcționarea locală. |
| D-015 | Un output are mai multe destinații; un input mai multe surse. | Blocul agregă; editorul nu agregă valori. |
| D-016 | Tipurile și ciclurile nu sunt respinse de editor. | Blocul validează semantic; Runtime controlează propagarea. |
| D-017 | Conexiunile se persistă ca `Input/Source@Ref` către output `IUuid`. | Outputul nu deține o a doua listă de destinații. |
| D-018 | Modificările grafului trec prin C++ și Undo/Redo, folosind `IUuid`. | QML nu deține graf și nu transmite indexuri filtrate. |

## Întrebări deschise prioritizate

| Prioritate | ID | Întrebare | De ce blochează |
| --- | --- | --- | --- |
| P0 | Q-001 | Care este semnătura Signal/Block API și cum este identificată sursa unui update? | Contractul tuturor blocurilor și callback-urilor. |
| P0 | Q-002 | Cum controlează Runtime-ul ciclurile și reentrarea? | Terminarea propagării și stabilitatea procesului. |
| P0 | Q-003 | Care sunt regulile schedulerului și ale thread-urilor? | Corectitudinea stării și a driverelor. |
| P0 | Q-004 | Ce API/ABI și ce reguli de compatibilitate au bibliotecile Custom? | Linkuirea și distribuția independentă. |
| P0 | Q-005 | Care sunt formatul manifestului, platformele și politica de versiuni? | Importul automat și Library Manager. |
| P1 | Q-006 | Ce transport și autentificare folosesc Configurator ↔ Runtime și UI ↔ Runtime? | Securitatea și interoperabilitatea. |
| P1 | Q-007 | Cum rulează `.js` pe web și mobil și ce API primește? | Reutilizarea și izolarea cardurilor. |
| P1 | Q-008 | Care este comportamentul la referințe, biblioteci sau porturi invalide: oprire atomică sau mod degradat? | Disponibilitate și siguranță. |
| P1 | Q-009 | Ce valori sunt retentive și cum se face reload? | Restart și actualizare proiect. |
| P1 | Q-010 | Ce înseamnă set, force și override în diagnosticare? | Evitarea comenzilor ambigue către instalație. |
| P2 | Q-011 | Cum sunt semnate pachetele și cum este administrat catalogul? | Supply-chain security. |
| P2 | Q-012 | Ce tehnologii și politici de acces folosește Cloud/VPN? | Accesul remote viitor. |

## Alternative ce nu trebuie amestecate

- **Callback direct vs. scan cycle:** callback-ul direct este confirmat pentru propagare; un scheduler poate coordona procesarea amânată, dar nu reintroduce căutarea de referințe.
- **Legacy vs. Custom:** integrarea internă nu trebuie extinsă implicit la biblioteci dinamice.
- **UI declarativ vs. JS liber:** flexibilitatea cardurilor nu trebuie să transforme `.js` într-un canal privilegiat.
- **Set vs. force:** sunt operații diferite până când semantica este decisă; nu se implementează sub aceeași comandă ambiguă.
- **SSH vs. Runtime protocol:** instalarea nu oferă automat o sesiune Runtime autentificată.
- **Discovery vs. pairing:** un răspuns broadcast nu stabilește încrederea.

## Registru de risc

| ID | Risc | Impact | Probabilitate | Mitigare propusă | Stare |
| --- | --- | --- | --- | --- | --- |
| R-001 | ABI Custom instabil | Crash sau recompilare completă | Ridicată | ABI/API versionat, teste de compatibilitate, manifest | Deschis |
| R-002 | Cicluri recursive | Blocare sau epuizare stivă | Ridicată | Strategie globală de propagare și teste de feedback | Deschis |
| R-003 | Acces concurent la blocuri | Corupție stare și rezultate nedeterministe | Ridicată | Model de execuție și thread-safety explicit | Deschis |
| R-004 | Diagnosticarea încarcă Runtime-ul | Întârziere IO sau logica automatizării | Medie | Cozi limitate, rate limit, prioritizare | Deschis |
| R-005 | Card `.js` nesigur | Compromitere UI sau comenzi neautorizate | Medie | Sandbox, API minim, autorizare Runtime | Deschis |
| R-006 | Pachete corupte sau incompatibile | Pornire eșuată ori comportament periculos | Medie | Amprente, semnătură, compatibilitate și validare | Deschis |
| R-007 | Schimbări de descriptor pierd date | Proiecte neîncărcabile | Medie | Migrații versionate și păstrare elemente necunoscute | Deschis |
| R-008 | Referințe lipsă gestionate diferit | Diferențe Configurator/Runtime | Medie | Reguli comune și rapoarte de validare | Deschis |
| R-009 | Credențiale stocate incorect | Expunere cont controller | Medie | Credential store și interzicere în XML/loguri | Deschis |
| R-010 | Fără teste automate în sursele inspectate | Regresii la XML, graf și Undo | Ridicată | Qt Test pentru model și teste de contract | Deschis |

Probabilitățile sunt evaluări arhitecturale, nu măsurători din producție.

## Validation gate înainte de extindere

O decizie de contract este considerată suficient de stabilă pentru implementare când:

1. are proprietar și document de domeniu actualizat;
2. definește datele, erorile și cazurile limită;
3. definește compatibilitatea și versionarea;
4. are exemple de flux și cel puțin un scenariu de eșec;
5. are criterii de test verificabile;
6. nu contrazice deciziile confirmate fără o schimbare explicită.

## Etape recomandate

| Etapă | Rezultat | Depinde de |
| --- | --- | --- |
| 1 | Finalizarea editorului de conexiuni și testele documentului | Specificația aprobată existentă |
| 2 | Contract Runtime pentru semnale, blocuri, scheduler și cicluri | Q-001…Q-003 |
| 3 | Manifest, pachet Custom și loader de referință | Q-004, Q-005 |
| 4 | Protocol Runtime și diagnosticare minimă | Q-006, Q-010 |
| 5 | UI generat și contract carduri | Q-007 |
| 6 | Provisioning, management avansat și Cloud | Contractele anterioare |

Etapele sunt **PROPUSE**, nu un calendar aprobat.

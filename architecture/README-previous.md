# Arhitectura STIx

- **Stare:** document vie, Full Mode
- **Actualizat:** 2026-12-19
- **Domeniu:** Configurator, Runtime, proiect, biblioteci, interfețe generate, comunicație și diagnosticare
- **Sursa de adevăr:** aceste fișiere Markdown; pagina HTML este numai o vizualizare

## Sinteză

STIx este o platformă pentru crearea, instalarea, executarea și diagnosticarea proiectelor de automatizare. Sunt confirmate două aplicații principale:

- **STIx Configurator:** aplicație desktop pentru editarea proiectelor, a logicii și a configurației, precum și pentru managementul controllerelor, deployment și diagnosticare.
- **STIx Runtime:** aplicație separată pentru Linux controller sau PC, care încarcă `Project.xml`, leagă semnalele prin callback-uri, execută blocurile și driverele și furnizează interfața web/mobile.

Cloud-ul este o extensie viitoare pentru proiecte, conturi și acces remote prin tunel VPN.

Nu au fost identificate constatări `Critical` în scanarea existentă. Recomandarea principală este să fixăm și să validăm contractele dintre subsisteme înainte de implementarea lor: modelul proiectului, pachetul bibliotecilor, ABI-ul Runtime, transportul și API-ul UI.

## Reguli de lectură

Etichetele au semnificație arhitecturală, nu estetică:

| Etichetă | Semnificație |
| --- | --- |
| **EXISTENT** | Confirmat direct în codul sau configurația inspectată. |
| **CONFIRMAT** | Decizie sau comportament-țintă declarat explicit de proprietarul proiectului. |
| **PROPUS** | Recomandare care nu trebuie tratată ca implementare sau decizie finală. |
| **NEDECIS** | Întrebare ce poate schimba arhitectura și necesită o decizie ulterioară. |
| **INFERAT** | Concluzie rezonabilă din dovezi, dar neconfirmată explicit. |

## Cuprins

| Document | Responsabilitate |
| --- | --- |
| [01. Arhitectura sistemului](01-system-architecture.md) | Actors, limite, containere și canale de comunicație |
| [02. Configurator](02-configurator.md) | Module existente, responsabilități și fluxuri desktop |
| [03. Runtime](03-runtime.md) | Încărcare, dependențe, semnale, callback-uri și execuție |
| [04. Modelul proiectului](04-project-model.md) | `Project.xml`, identități, schemă și conexiuni |
| [05. Biblioteci și interfețe](05-libraries-and-ui.md) | Legacy, Custom, Library Manager și UI web/mobile |
| [06. Comunicație și diagnosticare](06-communication-diagnostics.md) | Discovery, conectare, SSH, flash, stream și Cloud |
| [07. Decizii și riscuri](07-decisions-risks.md) | Decizii, alternative, întrebări deschise și registru de risc |
| [08. Reguli de dezvoltare](08-development-rules.md) | Reguli obligatorii, căi importante și handoff |

Documentul detaliat și aprobat pentru editorul de conexiuni este păstrat separat: [Connection Editor Design](../superpowers/specs/2026-12-19-connection-editor-design.md).

## Dovezi și limite ale inspecției

Au fost inspectate structura proiectului, `CMakeLists.txt`, sursele C++, fișierele QML, descriptorii XML și istoricul Git recent. Contextul Runtime, Cloud și mobile provine din cerințele explicite ale proprietarului.

Nu au fost furnizate surse pentru Runtime, server Cloud sau aplicații mobile. Acestea sunt documentate ca arhitectură-țintă, nu ca implementare existentă. Nu a fost executată o verificare runtime a aplicației și nu a fost găsită o suită de teste automate în sursele inspectate.

## Motivarea Full Mode

Sistemul are mai multe containere, persistență XML, biblioteci native, integrări externe, autentificare, criptare, deployment și fluxuri de diagnosticare. O notă compactă ar ascunde dependențe și riscuri semnificative.

## Cum corectăm arhitectura

1. Modificăm documentul Markdown corespunzător deciziei.
2. Marcăm elementele noi drept **PROPUS** până la confirmare.
3. Actualizăm deciziile, riscurile și întrebările afectate.
4. Verificăm că diagramele și textul spun același lucru.
5. Vizualizarea HTML reia conținutul direct din Markdown la următoarea încărcare.

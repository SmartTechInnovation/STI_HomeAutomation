# STIx Architecture

- **Document status:** complete set, waiting for the owner's review
- **Updated:** 2026-12-26
- **Source of truth:** these Markdown files. The interactive map `map/index.html` is generated from them.

## Start Here

1. Read [The Whole Picture](00-product/product-picture.md), then open the interactive map.
2. Read [Decisions](04-decisions/README.md), Section 2, to see what needs an answer.
3. Read the [Roadmap](05-delivery/roadmap.md) to see what is built first.

## Documents

| Part | Documents |
| --- | --- |
| **Product** | [The Whole Picture](00-product/product-picture.md), [Vision and Requirements](00-product/vision-and-requirements.md), [Domain Map](00-product/domain-map.md), [Glossary](00-product/glossary.md) |
| **System Design** | [System Context](01-system-design/system-context.md), [Containers](01-system-design/containers.md), [Deployment](01-system-design/deployment.md), [Data](01-system-design/data-architecture.md), [Security](01-system-design/security-architecture.md), [Execution Model, DEC-009](01-system-design/dec-009-execution-model.md), [Retention Strategy](01-system-design/retention-strategy.md), [Controller Partners](01-system-design/controller-communication.md), [Remote Access](01-system-design/remote-access.md), [Multiroom Audio](01-system-design/audio.md), [Saved History](01-system-design/history.md), [Push Notifications and the GSM Module](01-system-design/notifications.md), [Sun and Weather](01-system-design/sun-and-weather.md), [Live Video](01-system-design/camera.md), [Phones and Cars](01-system-design/phones-and-cars.md), [Registration and Paid Packages](01-system-design/registration-and-packages.md) |
| **Domains** | [Domains P01–P09](02-domains/README.md), [Contract Register](02-domains/contracts.md), [Block Library](02-domains/P05-libraries-extensibility/block-library.md), [Studio With Touch](02-domains/P02-engineering-authoring/touch.md), [Console, Terminal and Block Logs](02-domains/P08-diagnostics-operations/bottom-panel.md) |
| **Flows** | [Flows F01–F14](03-flows/README.md) |
| **Decisions** | [Decisions, questions and risks](04-decisions/README.md) |
| **Delivery** | [Roadmap](05-delivery/roadmap.md), [Plan for the Project Model](05-delivery/project-model-plan.md), [Traceability](05-delivery/traceability.md) |
| **Current Implementation** | [What exists in the code](90-current-implementation/README.md) |
| **Approved Designs** | [Blueprint](../superpowers/specs/2026-12-19-stix-product-architecture-blueprint-design.md), [Connection Editor](../superpowers/specs/2026-12-19-connection-editor-design.md) |

## Status Words

| Architecture Status | Meaning |
| --- | --- |
| **CONFIRMED** | Decided by the owner |
| **PROPOSED** | Recommended, not yet approved |
| **UNDECIDED** | Needs a decision |
| **INFERRED** | Concluded from evidence |

| Delivery Status | Meaning |
| --- | --- |
| **EXISTENT** | Proven in the code |
| **ÎN LUCRU** | Started |
| **URMEAZĂ** | Planned for a near stage |
| **VIITOR** | After the MVP |
| **BLOCAT** | Waits for a decision |

## When Documents Disagree

1. The newest decision of the owner wins.
2. Then `00-product/` and the approved System Context.
3. Then the other documents in the new structure.
4. The earlier files `01-…` to `08-…` and [their index](README-previous.md) remain for reference until the owner approves the new set.

## Making a Change

1. Change the Markdown file.
2. Mark new elements as PROPOSED until the owner confirms them.
3. Update the affected decisions, contracts and traceability.
4. Run `python3 map/build_map.py`. It reports broken links and unknown IDs, and rebuilds the map.

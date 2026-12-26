# ADR-016 — One list of quick actions for phones, cars and other smart home systems

- **Architecture status:** PROPOSED
- **Recorded:** 2026-12-26
- **Source:** The need is CONFIRMED by the owner on 2026-12-26: Android Auto, CarPlay, phone widgets, shortcuts, and automations with SmartThings, Google or Apple. The solution is PROPOSED

## Context

Widgets, shortcuts, cars and other smart home systems cannot show the cards of authors. Each has its own simple controls and its own rules.

## Decision

Core Gateway offers one short list of commands with their state. The native STIx View application uses it for widgets, shortcuts, phone automations, CarPlay and Android Auto. A Matter bridge on the controller uses it for Apple Home, Google Home and SmartThings. Core checks every command. Details are in [Phones and Cars](../01-system-design/phones-and-cars.md).

## Alternatives

| Alternative | Why It Was Not Chosen |
| --- | --- |
| Show the cards of authors everywhere | Not allowed in cars, and not possible in widgets |
| A separate connection for Apple, Google and Samsung | Three products to build, certify and maintain |
| Only a Matter bridge | No own widgets, shortcuts or car screens, and every user would need a hub |

## Consequences

Authors mark suitable commands once. The technology of the native application must allow parts written with the tools of Apple and Google. CarPlay depends on a permission from Apple, and selling the Matter bridge needs a paid certification.

## How to Verify

One marked action works in a widget, a shortcut, an iPhone automation and the car, and stops at once when the right is withdrawn.

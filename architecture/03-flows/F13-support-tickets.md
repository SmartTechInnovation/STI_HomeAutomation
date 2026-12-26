# F13 — Support Tickets

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Cloud R1, step 6
- **Domains:** [P08](../02-domains/P08-diagnostics-operations/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-014; see the [contract register](../02-domains/contracts.md)

## Purpose

A user reports a problem or an idea and follows its status.

- **Actors:** Any signed-in Cloud user
- **Before the flow:** The user has a Cloud account.
- **After the flow:** The user can find the ticket and its status.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F13.S01 | P09.C05 Cloud Accounts and Workspaces | Signs the user in | CT-014 |
| F13.S02 | Actor | Describes the problem and chooses the product or project | — |
| F13.S03 | P08.C08 Support Tickets | Shows exactly which diagnostic data would be attached | CT-014 |
| F13.S04 | Actor | Confirms or removes attachments | — |
| F13.S05 | P08.C08 Support Tickets | Creates the ticket and informs the user about changes | CT-014 |

## Data and Visible States

- **Data:** Ticket, chosen attachments, status.
- **States the user can see:** New, In progress, Waiting for user, Solved, Closed

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| Cloud unavailable | The text is kept for a later attempt |
| Attachment contains a secret | Known secret fields are removed; the user sees the final content |

## Diagnostics

Ticket number and history.

## Tests

- **F13.T01:** Create a ticket with and without attachments.
- **F13.T02:** Read another user's ticket: refused.

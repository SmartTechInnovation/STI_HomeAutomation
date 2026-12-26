# F08 — Cloud Projects and Workspaces

- **Document status:** PROPOSED FOR REVIEW; the flow ID, name and result are CONFIRMED
- **Stage:** Cloud R1, step 2
- **Domains:** [P01](../02-domains/P01-project-definition/README.md), [P02](../02-domains/P02-engineering-authoring/README.md), [P09](../02-domains/P09-identity-cloud-remote/README.md)
- **Contracts:** CT-001, CT-014; see the [contract register](../02-domains/contracts.md)

## Purpose

A project is saved to and reopened from a workspace.

- **Actors:** Installer
- **Before the flow:** The installer has a Cloud account and a workspace.
- **After the flow:** The Cloud copy equals the saved local project. No remote connection was opened.

## Steps

| Step | Responsible | Action | Contract |
| --- | --- | --- | --- |
| F08.S01 | P09.C05 Cloud Accounts and Workspaces | Signs the installer in and lists workspaces | CT-014 |
| F08.S02 | Installer | Chooses a workspace and saves the project | — |
| F08.S03 | P01.C03 Project Rules | Checks that the project contains no secrets | CT-001 |
| F08.S04 | P09.C06 Cloud Projects | Compares the revision and stores a new one | CT-014 |
| F08.S05 | P02.C01 Project Workspace | Later lists the Cloud Projects, and the installer opens one | CT-014 |
| F08.S06 | P01.C01 Project Document | Loads the copy as a normal local project | CT-001 |

## Data and Visible States

- **Data:** Project revisions, workspace membership.
- **States the user can see:** Signed in, Uploading, Saved, Outdated, Offline

## Errors and Recovery

| Error | What Happens |
| --- | --- |
| A newer revision exists | Studio offers to open it or to save under another name |
| Cloud unavailable | The local project is not affected; saving can be repeated |
| No right in the workspace | Refused |

## Diagnostics

Revision, author and time.

## Tests

- **F08.T01:** Save and reopen on another computer.
- **F08.T02:** Two people save the same project.
- **F08.T03:** Work without internet access.

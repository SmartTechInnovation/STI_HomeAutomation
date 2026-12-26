# End-to-End Flows

F01–F10 come from the Product Architecture Blueprint. F11–F14 were added when the owner approved the Domain Map on 2026-12-25, so this set has 14 flows.

| Flow | Result | Stage |
| --- | --- | --- |
| [F01 — Create Project](F01-create-project.md) | A valid project is authored, saved and reloaded. | MVP |
| [F02 — Prepare Deployment](F02-prepare-deployment.md) | A project and its packages are ready for one controller. | MVP |
| [F03 — Controller Provisioning](F03-controller-provisioning.md) | Core is installed and verified, and the controller is saved. | MVP |
| [F04 — Runtime Startup](F04-runtime-startup.md) | The project runs with everything resolved, or the reason is visible. | MVP |
| [F05 — Signal Propagation](F05-signal-propagation.md) | A value travels from a device through blocks to its consumers by direct callbacks. | MVP |
| [F06 — Visualization and Command](F06-visualization-and-command.md) | A user sees current values and controls an assigned function. | Web MVP; native post-MVP |
| [F07 — Diagnostics](F07-diagnostics.md) | An installer finds the cause of a problem and makes a permitted change. | MVP |
| [F08 — Cloud Projects and Workspaces](F08-cloud-projects.md) | A project is saved to and reopened from a workspace. | Cloud R1, step 2 |
| [F09 — Remote Engineering Access](F09-remote-engineering-access.md) | An installer configures and diagnoses a controller from another location. | Remote Future |
| [F10 — Remote Visualization Access](F10-remote-visualization-access.md) | An end user controls the application from outside the building. | Remote Future |
| [F11 — Library Marketplace and Publishing](F11-library-marketplace-and-publishing.md) | An expert publishes a package, and an installer finds, buys or downloads it. | Cloud R1, steps 4 and 5 |
| [F12 — Hardware Registration and License Transfer](F12-hardware-registration-and-license-transfer.md) | A controller is registered, and a paid right moves to replacement hardware. | Cloud R1, steps 3 and 5 |
| [F13 — Support Tickets](F13-support-tickets.md) | A user reports a problem or an idea and follows its status. | Cloud R1, step 6 |
| [F14 — Plant Management and Custom Dashboards](F14-plant-management-and-dashboards.md) | A person sees several assigned systems on one page. | Later Future |

F09 and F10 are separate flows with different actors, rights and tests. The blueprint describes them as tunnels through Cloud; the approved requirements now assign them to the independent STIx Link service, and [Remote Access](../01-system-design/remote-access.md) describes the transport (DEC-011).

# Traceability

- **Document status:** PROPOSED FOR REVIEW
- **Rule:** requirement → domain → component → flow → contract → test → delivery stage

Each requirement's acceptance criterion is in [Vision and Requirements](../00-product/vision-and-requirements.md). Test IDs refer to the flow and domain documents. The flow column lists flows in which a responsible component takes part. The test column names the test set of each responsible domain; the acceptance criterion remains the deciding test.

## Functional Requirements

| Requirement | Domains | Components | Flows | Contracts | Test Sets | Stage |
| --- | --- | --- | --- | --- | --- | --- |
| FR-001 | P01, P02 | P01.C01, P02.C01, P02.C06 | F01, F08 | CT-001, CT-014 | P01.T, P02.T | MVP |
| FR-002 | P01, P02 | P01.C02, P02.C02 | F01 | CT-002 | P01.T, P02.T | MVP |
| FR-003 | P02, P04 | P02.C05, P04.C01, P04.C03, P04.C05 | F01, F04, F05 | CT-002, CT-005 | P02.T, P04.T | MVP |
| FR-004 | P02, P05 | P02.C02, P02.C04, P05.C01 | F01 | CT-002 | P02.T, P05.T | MVP |
| FR-005 | P02 | P02.C03 | F01 | CT-001 | P02.T | MVP |
| FR-006 | P01 | P01.C01, P01.C02, P01.C05 | F01, F04, F08 | CT-001 | P01.T | MVP |
| FR-007 | P01, P02, P03, P05 | P01.C03, P02.C08, P03.C06, P05.C03 | F01, F02, F04, F08 | CT-001, CT-007, CT-008 | P01.T, P02.T, P03.T, P05.T | MVP |
| FR-008 | P03 | P03.C08 | F02, F04 | — | P03.T | MVP |
| FR-009 | P05 | P05.C05 | F02, F04 | CT-004 | P05.T | MVP |
| FR-010 | P05 | P05.C01, P05.C02, P05.C09 | F01, F02, F04, F11 | CT-002, CT-003 | P05.T | MVP |
| FR-011 | P05, P07 | P05.C03, P05.C04, P07.C04 | F02, F04, F11, F12 | CT-003, CT-007, CT-015 | P05.T, P07.T | MVP |
| FR-012 | P01, P03 | P01.C05, P03.C01 | F04 | CT-001 | P01.T, P03.T | MVP |
| FR-013 | P03 | P03.C01, P03.C03 | F04, F05, F06 | CT-004, CT-008 | P03.T | MVP |
| FR-014 | P03 | P03.C02 | F04, F05, F07 | CT-008 | P03.T | MVP |
| FR-015 | P03 | P03.C03, P03.C04 | F04, F05, F06 | CT-004, CT-008 | P03.T | MVP |
| FR-016 | P03 | P03.C05 | F04, F05 | — | P03.T | MVP |
| FR-017 | P04 | P04.C02, P04.C03, P04.C04, P04.C05 | F04, F05 | CT-005 | P04.T | MVP |
| FR-018 | P01, P06 | P01.C06, P06.C01, P06.C04 | F04, F06 | CT-001, CT-009 | P01.T, P06.T | MVP |
| FR-019 | P05, P06 | P05.C06, P06.C05 | F06 | — | P05.T, P06.T | MVP |
| FR-020 | P06 | P06.C02, P06.C03, P06.C04, P06.C06 | F05, F06, F10 | CT-009 | P06.T | MVP |
| FR-021 | P06 | P06.C02, P06.C03, P06.C07, P06.C08 | F05, F06, F10 | CT-009 | P06.T | Web — MVP; Native — Post-MVP |
| FR-022 | P08 | P08.C01, P08.C02, P08.C04 | F07, F09 | CT-006, CT-013 | P08.T | MVP |
| FR-023 | P04, P08 | P04.C06, P08.C02, P08.C03, P08.C05 | F04, F07 | CT-008, CT-013 | P04.T, P08.T | MVP |
| FR-024 | P07 | P07.C01 | F03 | CT-011 | P07.T | MVP |
| FR-025 | P07 | P07.C02 | F03 | — | P07.T | MVP |
| FR-026 | P07, P09 | P07.C05, P09.C01 | F02, F03, F06, F07, F09, F10, F14 | CT-006, CT-009, CT-013 | P07.T, P09.T | MVP |
| FR-027 | P09 | P09.C02 | F03, F07, F09, F10 | CT-006, CT-009, CT-012 | P09.T | MVP |
| FR-028 | P07 | P07.C03 | F03 | CT-012 | P07.T | MVP |
| FR-029 | P09 | P09.C06 | F08 | CT-014 | P09.T | Cloud — Future |
| FR-030 | P09 | P09.C10 | F09, F10, F14 | CT-016 | P09.T | Remote — Future |
| FR-031 | P06, P09 | P06.C08, P09.C10 | F09, F10, F14 | CT-016 | P06.T, P09.T | Remote — Future |
| FR-032 | P09 | P09.C11 | F09, F10 | CT-014, CT-016 | P09.T | Remote — Future |
| FR-033 | P09 | P09.C05 | F08, F12, F13, F14 | CT-014 | P09.T | Cloud — Future |
| FR-034 | P09 | P09.C09, P09.C10 | F09, F10, F14 | CT-016 | P09.T | Remote — Future |
| FR-035 | P09 | P09.C09 | F09, F10 | CT-016 | P09.T | Remote — Future |
| FR-036 | P09 | P09.C10 | F09, F10, F14 | CT-016 | P09.T | Remote — Future |
| FR-037 | P07, P09 | P07.C06, P09.C07 | F08, F09, F10, F12 | CT-007, CT-014 | P07.T, P09.T | Cloud + Remote — Future |
| FR-038 | P09 | P09.C05 | F08, F13, F14 | CT-014 | P09.T | Cloud — Later Future |
| FR-039 | P06 | P06.C09 | F14 | CT-009 | P06.T | Cloud — Later Future |
| FR-040 | P05 | P05.C07 | F11 | CT-014 | P05.T | Cloud — Future |
| FR-041 | P05 | P05.C08 | F11 | CT-003 | P05.T | Cloud — Future |
| FR-042 | P09 | P09.C08 | F02, F04, F11, F12 | CT-015 | P09.T | Cloud + Runtime — Future |
| FR-043 | P07, P09 | P07.C06, P09.C08 | F11, F12 | CT-007, CT-015 | P07.T, P09.T | Cloud — Later Future |
| FR-044 | P08 | P08.C08 | F13 | CT-014 | P08.T | Cloud — Future |
| FR-045 | P02 | P02.C06 | F01 | CT-001 | P02.T | MVP |
| FR-046 | P01, P03 | P01.C07, P03.C07 | F04 | — | P01.T, P03.T | MVP |
| FR-047 | P03, P08 | P03.C06, P08.C05 | F04 | CT-008 | P03.T, P08.T | MVP |
| FR-048 | P01 | P01.C01 | F01, F08 | CT-001 | P01.T | After MVP (PROPOSED) |
| FR-049 | P04 | P04.C07 | F05 | — | P04.T | After MVP (PROPOSED) |
| FR-050 | P04 | P04.C08 | F06 | — | P04.T | After MVP |
| FR-051 | P03 | P03.C09 | F06 | — | P03.T | After MVP |
| FR-052 | P06 | P06.C10 | F06 | — | P06.T | After MVP |
| FR-053 | P03 | P03.C08 | F06 | — | P03.T | After MVP |
| FR-054 | P03, P04 | P03.C08, P04.C09 | F06 | — | P03.T, P04.T | After MVP |
| FR-055 | P06 | P06.C11 | F06 | — | P06.T | After MVP |
| FR-056 | P06 | P06.C11 | F06 | — | P06.T | After MVP |
| FR-057 | P04, P06 | P04.C10, P06.C11 | F06 | — | P04.T, P06.T | After MVP |
| FR-058 | P04 | P04.C11 | F05 | — | P04.T | After MVP |
| FR-059 | P02 | P02.C02 | F01 | CT-002 | P02.T | MVP; iPad application after MVP (PROPOSED) |
| FR-060 | P08 | P08.C05 | F04, F07 | — | P08.T | MVP |
| FR-061 | P08 | P08.C09 | F07 | — | P08.T | MVP |
| FR-062 | P08 | P08.C10 | F07 | — | P08.T | MVP |
| FR-063 | P09 | P09.C11 | F09, F10 | CT-014, CT-016 | P09.T | Remote — Future |

## Non-Functional Requirements

| Requirement | Domains | Components or Document | Verified By | Stage |
| --- | --- | --- | --- | --- |
| NFR-001 | P01 | P01.C03 | P01.T | MVP |
| NFR-002 | P03 | P03.C01, P03.C03 | P03.T | MVP |
| NFR-003 | P03 | P03.C06 | P03.T | MVP |
| NFR-004 | P01, P05 | P01.C04, P05.C04 | P01.T, P05.T | MVP |
| NFR-005 | P04, P09 | P04.C07, P09.C02 | P04.T, P09.T | MVP + Remote |
| NFR-006 | P06, P09 | P06.C06, P09.C01, P09.C03 | P06.T, P09.T | MVP + Cloud/Remote |
| NFR-007 | P09 | P09.C04 | P09.T | MVP + Cloud/Remote |
| NFR-008 | P04, P06, P08 | P04.C06, P06.C02, P08.C01, P08.C10 | P04.T, P06.T, P08.T | MVP |
| NFR-009 | P01–P08 | [Deployment Architecture](../01-system-design/deployment.md) | MVP exit scenario without internet access | MVP |
| NFR-010 | P08 | P08.C04, P08.C07 | P08.T | MVP + Cloud/Remote |
| NFR-011 | P03, P07 | P03.C06, P07.C04 | P03.T, P07.T | MVP + Cloud/Remote |
| NFR-012 | P06 | P06.C05 | P06.T | MVP |
| NFR-013 | P03, P06, P08, P09 | DEC-003 is open | Measurements against DEC-003 | To Be Measured |
| NFR-014 | P03, P04, P05, P07, P09 | DEC-004 is open | Load tests against DEC-004 | Cloud R1 + To Be Measured |
| NFR-015 | P01–P09 | [Contract register](../02-domains/contracts.md) | Success, failure and compatibility tests for each contract | MVP + Cloud/Remote |
| NFR-016 | P06 | P06.C02, P06.C07 | P06.T | MVP + Cloud/Remote |
| NFR-017 | P07, P08 | P07.C05, P08.C05, P08.C06 | P07.T, P08.T | MVP + Cloud/Remote |
| NFR-018 | P01, P02 | P01.C01, P01.C04, P02.C07 | P01.T, P02.T | MVP |
| NFR-019 | P09 | [Deployment Architecture](../01-system-design/deployment.md) | Outage tests of Cloud and Link | Cloud + Remote — Future |
| NFR-020 | P01–P09 | [Roadmap](roadmap.md) | Contribution test by a person outside the project | Continuous |

## Validation Result

- Functional requirements: 63, each with a domain, a component and a flow.
- Non-functional requirements: 20, each with a responsible domain and a way to verify it.
- Components: 82 in 9 domains. Every component serves at least one requirement.
- Components that support flows without being named in a step or recovery action: P01.C02, P01.C04, P01.C07, P02.C07, P03.C08, P03.C09, P04.C02, P04.C07, P04.C08, P04.C09, P04.C10, P04.C11, P05.C06, P05.C09, P06.C04, P06.C05, P06.C08, P06.C10, P06.C11, P08.C06, P08.C09, P08.C10, P09.C03, P09.C04.

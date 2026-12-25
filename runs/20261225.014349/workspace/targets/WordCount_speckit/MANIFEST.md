# MANIFEST: WordCount_speckit
updated:     2026-12-25T01:43:49+00:00
state:       approved
blocks:      1
source:      speckit

applied_specs: |
  speckit/001-word-count-us1.md sha256=60a083983502f8e8e0017e09731bd35901a80c88e75ac0f3672b3827da87ea8b commit=fc23282904948ec366355df04f17f8743612e998 applied_by=block-1 applied_at=2026-12-25T01:45:13+00:00 build_sha256=d97694abda6c260349e9224010b8c5d3ea4b62bb915c2f24b4599c88692cfd75
## story 1: 001-word-count US1: Count the words on standard input
id:           001-word-count-us1
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
type:         service
kind:         capability
phase:        1
block:        1
implements:   speckit/001-word-count-us1.md
context:      specs/001-word-count/spec.md, .specify/memory/constitution.md
instructions: |
  Implement 001-word-count US1: Count the words on standard input from the Spec Kit sources for 001-word-count in context. They are authoritative; do not edit them.
  Scope: User Story 1 only.
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   builder
acceptance:   yes
state: closed/implemented

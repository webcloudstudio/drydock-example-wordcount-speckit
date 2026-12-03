# MANIFEST: WordCount_speckit
updated:     2026-12-03T22:03:34+00:00
state:       approved
blocks:      1
source:      speckit

applied_specs: |
  speckit/001-word-count-us1.md sha256=4dedf301d2243c26559750344b45d395587c3a9367ffdcb92badfb0dbf0c496e commit=9939179dbe4268b64fa8ffe9e8874e13e442a2a0 applied_by=block-1 applied_at=2026-12-03T22:04:47+00:00 build_sha256=2bb4846a39f8f5a65d1e48106922a25dbb590538e2d610f11593fa818b51bb29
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

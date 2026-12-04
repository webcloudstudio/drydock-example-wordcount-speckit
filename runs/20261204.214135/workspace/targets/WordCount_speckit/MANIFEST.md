# MANIFEST: WordCount_speckit
updated:     2026-12-04T21:41:35+00:00
state:       approved
blocks:      1
source:      speckit

applied_specs: |
  speckit/001-word-count-us1.md sha256=693f94af763a8cc7745ee0af597572d72ca57f0446df1743093816df400b1b24 commit=125dbf49721037579f767d390bc4e3ce973e59fb applied_by=block-1 applied_at=2026-12-04T21:42:56+00:00 build_sha256=bc420d23c1f97d24a53ac59291c4d2ccff2a81b29858f2cfd24346aab1ba0aa9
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

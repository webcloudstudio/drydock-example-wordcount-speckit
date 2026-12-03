# MANIFEST: WordCount_speckit
updated:     2026-12-03T17:04:07+00:00
state:       approved
blocks:      1
source:      speckit

applied_specs: |
  speckit/001-word-count-us1.md sha256=453ae59e55fd161996f968237781fac3cdb19adea330ce03b3a8fd55e2d7f784 commit=6912b72a8401fc20f04ce25be53a1b4e5ad91fd6 applied_by=block-1 applied_at=2026-12-03T17:05:18+00:00 build_sha256=cdd88e348d3e826580d18647386de4fc20e552902639dd0f3fc5c9dc5ed0cdd6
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

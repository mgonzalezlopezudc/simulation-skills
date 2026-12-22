---
name: simulation-conformance-review
description: Compare simulation assertions to normative clauses across projects when auditing test coverage.
---

Freeze the test revision, selected roles and editions. Keep the project's evidence boundary. In a test-only review use only permitted fixtures, helpers and primary sources. Report what cannot be observed.

For each assertion record the requirement, trigger, fixture inputs, observable, comparison and a violating execution that would still pass. Distinguish packet generation from reception and payload validation from round-trip agreement. Check nonempty observations, identity across retries, time bounds, and a positive witness for absence checks.

Build coverage independently from the edition's mandatory and conditional requirements. Map applicable requirements to test paths and individual assertions. Label partial checks, unsupported roles, optional behavior and missing evidence separately. A test count cannot establish coverage.

---
name: omnetpp-fixture-review
description: Review OMNeT++ .test fixture mechanics, effective parameters and executable test oracles.
---

Read the .test sections together. Resolve generated files, includes, configuration inheritance, pattern precedence and run selection. Record whether the oracle runs in the simulation, a shell command or an output comparison. Check the command's status reaches the harness. A pipeline can hide an earlier failure.

Check each threshold at the boundary and on both sides when applicable. For event-based expectations verify the observation window extends past the last permissible event. Require the fixture to fail if the expected callback never fires. Check assertions remain effective in the requested build mode. Use the project's own runner and build instructions.

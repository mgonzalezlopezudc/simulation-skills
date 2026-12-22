---
name: omnetpp-run-checks
description: Check OMNeT++ launch configuration, run identity, diagnostic traces and comparison inputs before interpreting simulation results.
---

Record simulator and model versions, build mode, loaded library paths, configuration, run number, seeds and effective time limit. Preserve the scenario working directory for relative inputs. Give each run a fresh result directory.

Before comparing runs check termination reason, measurement window, warmup and recording flags. Match scalar run IDs with the requested configuration and repetition. Treat a missing recording differently from a recorded zero. For paired comparisons vary only the selected factor and retain failed runs in the accounting.

## Establish the effective run

Use the project's launcher in the scenario directory. Supply the same INI, configuration, run number and overrides used for the failing run. Ask for `-q sectioninheritance` to see fallback sections, then `-q runconfig` with the selected run to inspect expansion. Check the instantiated NED type and the first matching assignment before changing a wildcard.

For debugging, match the executable, model libraries and build mode. Confirm the loaded image path in LLDB before interpreting a pending breakpoint. For a separate opp_repl checkout, source its environment and compare `command -v opp_repl` with `python3 -c 'import opp_repl; print(opp_repl.__file__)'`. Record missing runners as unexecuted checks.

## Compare traces

For Cmdenv enable `--cmdenv-express-mode=false` and use `'--cmdenv-log-prefix=[%l] event=%e time=%t module=%M: '`. Put the specific module log level above its catchall in the INI file. Correlate by event number and simulation time. For packet captures use separate files for each observation point, count records with `capinfos -c` and inspect the link type before applying TShark display filters. Missing capture records alone cannot identify a model drop.

For statistical regression, start with comparable scalar identities and run sets. Pair at the replication level when seeds match. Investigate missing rows or a changed sample count before comparing confidence intervals or updating baselines.

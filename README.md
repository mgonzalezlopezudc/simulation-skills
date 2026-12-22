# Shared simulation skills

Edit the six shared skills under `skills/`. Their dependency and resource lists live in `profile.json`. Select them through each consumer's `worktree-profile.json`. Keep project launchers, build configuration, test selection and evidence boundaries with the consuming project.

All six skills ship in the default standalone INET package. The core profile carries fixture, run, conformance and event log guidance. The results profile adds analysis and plotting. Run `python3 ../worktree-tools/sync-bundles.py` to detect drift and review any differences before updating those copies. Edit common guidance here. Generate `agents/openai.yaml` from the INET suite manifest and mirror it here when the metadata changes.

## Checks

Run `python3 -B -m unittest discover -s tests -v` with pandas and Matplotlib installed. The tests supply synthetic Scave results and exercise inventory, SVG output and incompatible units. The [GitHub Actions workflow](.github/workflows/validate.yml) also resolves both consumer profiles and compares portable INET copies against pinned revisions. Verify actual result files separately in the OMNeT++ environment.

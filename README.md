# Shared simulation skills

Edit the six shared skills under `skills/`. Their dependency and resource lists live in `profile.json`. Select them through each consumer's `worktree-profile.json`. Keep project launchers, build configuration, test selection and evidence boundaries with the consuming project.

The three original OMNeT++ skills also ship in standalone INET packages. Run `python3 ../worktree-tools/sync-bundles.py` to detect drift and review any differences before updating those copies. Keep generated INET metadata consistent with the INET suite manifest.

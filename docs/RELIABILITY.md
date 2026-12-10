# YBTech7 reliability and release runbook

## Deployment
Source branch: main. Build: python3 scripts/build_site.py. Validate: python3 scripts/check_site.py. Publish folder: _site.

If Pages configure action reports 404, set Settings > Pages > Build and deployment > GitHub Actions manually. This is a repository-level setting; a commit alone does not activate Pages.

## Release checklist
1. Use a reviewed pull request, preserve existing artwork and verify no credentials are included.
2. Require Showcase validation and CodeQL checks wherever available.
3. Build _site and confirm all graphics, links, HTML, manifest and scripts are present.
4. Merge after gates pass; confirm published homepage and project gallery return HTTP success.
5. Record deployed commit and workflow URL; inspect the dated availability report.

## Rollback
Identify the latest successful release commit, revert the breaking change through a new PR, rerun all checks and Pages deployment, and confirm URLs. Do not force push over unrelated work.

## Incident process
Check failed workflow steps and the generated evidence artifact. Distinguish failed build, missing Pages enablement, broken graphics, browser defects, dependency security findings, and transient external outages. Never hide a failing check or publish false uptime.

## Evidence limits
Availability is sampled daily, not continuous monitoring or an SLA. The dashboard uses public GitHub data and historical runs. A successful workflow is not proof of commercial completion. Other application repositories are deliberately excluded.

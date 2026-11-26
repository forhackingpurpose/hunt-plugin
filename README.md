# HUNT — cross-agent security review skills

HUNT packages 11 reusable skills for authorized security assessment evidence review, architecture, business logic, reporting and retrospective improvement. Based on the supplied REK source inventory and HUNT V3. Original REK copyright is retained in LICENSE. No upstream scanner binaries, tokens, or configuration are included.

## Install locally
Clone your published repository, then from its root run one of:

```sh
python3 scripts/install.py claude --project /path/to/project
python3 scripts/install.py cursor --project /path/to/project
python3 scripts/install.py opencode --project /path/to/project
python3 scripts/install.py codex --project /path/to/project
```

The installer copies skills without overwriting existing folders. Restart your agent and ask it to use the `hunt` skill. Claude and Cursor plugin manifests are provided as integration candidates; native marketplace schema and discovery have not been tested. OpenCode and Codex use skill directories, not executable plugin hooks. Agent versions may differ.

## Workflow
Scope → preflight → inventory → services → architecture → endpoints → logic → evidence → report → retrospective. Review existing authorized artifacts, record missing inputs, distinguish candidates from confirmed findings, and require human approval for methodology changes. No autonomous scanning or exploitation is included.

## Validate
Run `python3 -m pip install -r requirements-dev.txt`, then `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v`. GitHub Actions repeats both checks. This is not a platform integration test.

## Source attribution
See LICENSE and docs/rek-source-map.md. REK authors: Jayresearcher, NarutoX, Ninza. This repository is a derivative skills project, not an official upstream release.

## v1.0.1
Fixed missing service stage, strengthened metadata validation, and added installer regression tests. Python 3.9+ required. Native agent runtime tests remain pending.

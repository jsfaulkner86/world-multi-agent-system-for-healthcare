# Changelog

All notable changes to this project are documented here.

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
Versioning: [Semantic Versioning](https://semver.org/spec/v2.0.0.html)

## [Unreleased]

### Fixed
- The app crashed at start-up on a fresh install: CrewAI 1.x rejects the LangChain model and tools it was given. The coordinator now uses `crewai.LLM`, direct calls use `.call()`, and all tools use CrewAI's `@tool`
- `get_patient_summary` called the FHIR tools as plain functions, which tools don't allow; it now uses `.run()`

### Changed
- `crewai` pinned to 1.x; LangChain packages removed from requirements (no longer used)

### Added
- CI runs the test suite on every push and pull request
- Contributing guide
- MIT LICENSE file (the README already stated MIT; the link was broken)
- Code of conduct, issue forms, pull-request template and monthly Dependabot updates
- CI badge and a contributing-and-security section in the README

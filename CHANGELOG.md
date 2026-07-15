# Changelog

All notable changes to this project are documented here. Format: Keep a Changelog;
versioning: SemVer for the package. The cross-package *contract* is versioned
separately (see `iontrap_fields.contracts.CONTRACT_VERSION`).

## [Unreleased]
### Added
- M0 repository bootstrap: packaging, MIT licence, contracts module
  (`FieldModel`, regime/convention enums, `CONTRACT_VERSION = 1.0.0`), CI, logbook.
- `CITATION.cff`; `__version__` export (via `importlib.metadata`); PyPI `classifiers`.
- `FieldModel` conformance smoke tests (structural `isinstance` checks).

### Changed
- `Regime` / `RFAmplitudeConvention` are now real `str, Enum` types (were `Literal`
  aliases), delivering runtime membership/validation ("enums not prose").
- `FieldModel.phi_dc` / `phi_rf` / `b_field` carry explicit return types; the exact
  return-array layout is provisional at M0 and is finalized in Spike A.
- Dropped the unused `scipy` runtime dependency (returns in Spike A when needed).

### Fixed
- `mypy --strict src` now passes (was failing on missing return annotations, which
  had turned the CI matrix red on every leg).

# autoconf

## Overview

Autoconf is GNU software for generating `configure` scripts that help source packages adapt to different Unix-like build environments. The upstream manual describes it as a package for creating scripts to configure source code packages using templates and an M4 macro package. In practical terms, it is part of the classic GNU build toolchain and is commonly used when a project ships `configure.ac` or related build metadata. (<a href="https://www.gnu.org/software/autoconf/manual/autoconf.html" target="_blank" rel="noopener noreferrer">gnu.org</a>)

For NiceOS, this package exists so that build systems and development workflows can use a maintained distribution build of Autoconf instead of depending on ad hoc local copies. The package is most relevant to people who build or maintain software from source, especially when upstream projects still rely on Autoconf-generated configuration scripts. (<a href="https://www.gnu.org/software/autoconf/manual/autoconf.html" target="_blank" rel="noopener noreferrer">gnu.org</a>)

## Purpose and typical use cases

Typical use cases include:

- generating `configure` scripts from `configure.ac`
- preparing software builds for packaging in RPM-based distributions
- bootstrapping upstream source trees that use the GNU build system
- regenerating configuration helpers during package maintenance, when the upstream project requires it
- diagnosing portability issues in build configuration logic

Typical users include:

- RPM packagers and distribution maintainers
- upstream developers who work on build system files
- CI/CD maintainers who need reproducible build preparation steps
- release engineers and build automation users
- developers debugging portability or configuration checks

If a package update changes the upstream build system, maintainers should verify whether regenerated configuration files are expected, whether the package still builds without extra bootstrap steps, and whether the update changes the toolchain requirements. If that is not obvious from the upstream release notes or build files, NiceOS maintainers should verify it before relying on it. (<a href="https://www.gnu.org/software/autoconf/manual/autoconf.html" target="_blank" rel="noopener noreferrer">gnu.org</a>)

## Upstream project

Upstream project home: <a href="https://www.gnu.org/software/autoconf" target="_blank" rel="noopener noreferrer">GNU Autoconf</a>

The upstream manual is the main authoritative reference for behavior and usage. It also notes that Autoconf is intended to be used together with other GNU build tools in some workflows, and that its generated scripts are used at build time rather than by end users of the software. (<a href="https://www.gnu.org/software/autoconf/manual/autoconf.html" target="_blank" rel="noopener noreferrer">gnu.org</a>)

## Dist-git repository contents

This dist-git repository is organized as follows:

- `SPECS/` — RPM spec files and packaging logic
- `SOURCES/` — source manifest and metadata files used to track the upstream source inputs
- `METADATA/` — repository metadata used by the distribution packaging workflow
- `SBOM/` — software bill of materials material, if present for this package

Large upstream source archives are intentionally not stored in this Git repository. Instead, the repository keeps source integrity metadata in `SOURCES` manifests so maintainers can verify what should be fetched for a build without committing the large archive itself.

## Source storage and integrity policy

The source policy for this repository is to keep large upstream archives out of Git and store integrity-tracking information in manifest files under `SOURCES/`. This keeps the repository lightweight and reviewable while still preserving the mapping between packaging metadata and upstream inputs.

When reviewing a change, check that the manifest still points to the intended upstream source and that no unexpected source material has been added to the repository. Do not rely on mutable local cache state when validating package inputs.

## NiceOS maintenance notes

Before updating this package, NiceOS maintainers should check:

- whether upstream changed the build system or bootstrap procedure
- whether the spec file needs changes for new build-time requirements
- whether any generated packaging metadata or helper files need regeneration
- whether the `SOURCES` manifest still matches the intended upstream input set
- whether SBOM content, if maintained here, needs a refresh
- whether the update introduces packaging changes that affect source discovery, build order, or bootstrap commands

Risks to consider:

- build-time changes in upstream Autoconf behavior may affect packages that depend on generated `configure` scripts
- regenerating files can introduce diffs unrelated to functional changes
- an update may require coordination with related build tools or macros in the distribution
- if upstream release notes are incomplete, maintainers should verify assumptions locally before pushing the update

If a change depends on behavior not confirmed by the package metadata or upstream documentation, NiceOS maintainers should verify it before relying on it.

## Build and verification checklist

For RPM maintenance work, a practical checklist is:

1. Review the spec file and source manifests in `SPECS/` and `SOURCES/`.
2. Confirm the upstream reference and any required bootstrap steps.
3. Verify that the source manifest matches the intended upstream input.
4. Build the package in a clean environment.
5. Inspect the build log for unexpected bootstrap, macro, or helper-file regeneration.
6. Run the package test or smoke-check steps available to the distribution.
7. Confirm installed files, subpackages, and script outputs match expectations.
8. Check that no large source archives or other accidental binary payloads were added to Git.
9. Review the resulting diff for packaging-only changes versus upstream changes.
10. If the update changes generated files, make sure the regeneration is intentional and reproducible.

## References

- <a href="https://www.gnu.org/software/autoconf" target="_blank" rel="noopener noreferrer">GNU Autoconf</a>
- <a href="https://www.gnu.org/software/autoconf/manual/autoconf.html" target="_blank" rel="noopener noreferrer">GNU Autoconf manual</a>

## Russian documentation

See [README_RU.md](README_RU.md) for the Russian version of this documentation.

## Dist-git repository notes

- Package repository: `rpms/autoconf`
- NiceOS branch: `niceos-5.2`
- This README is intentionally stable and does not include EVR, source archive checksums or lock hashes.

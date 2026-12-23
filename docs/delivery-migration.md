# DynaBee delivery verification

DynaBee and DynaBee.Testing are the two packable libraries, each targeting net8.0, net9.0 and net10.0. Native MSBuild evaluation of the baseline recorded in `eng/package-inventory.json` excludes the test project and benchmark executable from packaging. The migration preserves MinVer, explicit dependency versions, existing symbols and both **99% line and branch coverage** floors.

## Read-only source checks

The source-main/PR workflow restores with all-severity direct/transitive NuGet audit, builds every solution project, executes all three runtimes, measures the existing net8 coverage surface, runs analyzers and requires paired filtered/unfiltered security reports bound to actual restored projects/frameworks. Publishing permissions and credentials are absent. Every source-main SHA has its own non-cancelling verification identity; PR updates may cancel older PR runs.

With Python 3.12, SDKs/runtimes for .NET 8, 9 and 10, use a fresh checkout:

```sh
python -m unittest discover -s eng/tests -v
python eng/verify.py restore --version 0.0.0-local.1
python eng/verify.py build --version 0.0.0-local.1
python eng/verify.py test --version 0.0.0-local.1
python eng/verify.py analyzers --version 0.0.0-local.1
python eng/audit.py
```

Use one consistent verification version through restore/build/test/pack. Conflicting INTERNAL_VERSION, PUBLIC_VERSION or PACKAGE_VERSION values fail. An unselected version preserves the source MinVer provider. Coverage requires fresh evidence; retain previous artifacts outside the checkout before another qualification. Byte-identical collector/attachment copies count once; conflicting datasets, missing counts or either below-floor metric fail. Reports remain under `artifacts/coverage`, `artifacts/test-results` and `artifacts/security`.

## Publication boundaries

This migration removes the old source-main/manual shortcut to public NuGet publication. Source workflows cannot publish. The authorized private controller separately derives a successful push-to-main run identity from GitHub, checks out its exact SHA, executes the reviewed explicit two-package profile and retains immutable private package/dependency/hash/privacy evidence. Private build numbering never selects public SemVer or edits release markers. Inventory does not activate a registry entry.

The release-source workflow is also read-only. It requires a stable `releases/vX.Y.Z` branch and matching marker/changelog, then repeats verification. These shape checks grant no human acceptance or publication authority. Public promotion requires the controller's independently verified current human acceptance of the complete delivery/dependency cohort, accepted source ancestry, final stable package qualification and fresh consumer checks. Main, PRs, unauthorized context and missing/stale acceptance cannot become publishing authorization from a source workflow.

The initial VM qualification passed 357 tests per runtime, with 99.8516% line and 99.1132% branch coverage; build/analyzers had zero warnings/errors and all four projects passed dependency audit. A fixture-only local package consumer passed for all three frameworks. This evidence is not a live private publication, independent review, QA/UAT or public release. Track adoption and the paired private-controller profile in [EC-342](https://elysiumcoding-team-dev.atlassian.net/browse/EC-342).

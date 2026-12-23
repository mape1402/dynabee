# Delivery migration inventory

EC-342 evaluates the existing library outputs before changing their verification and publishing entry points. Native MSBuild evaluation at the source recorded in `eng/package-inventory.json` identifies two packages: DynaBee and DynaBee.Testing, both targeting net8.0, net9.0 and net10.0. The test project and benchmark executable are explicitly excluded from packaging.

Retain the current SDK/framework coverage, the stronger99percent line AND branch coverage floors, MinVer and explicit dependency versions. Static MSBuild Version1.0.0 evaluation is not an executed MinVer/history result or a selected public release version. Internal qualification must use a consistent immutable version across restore, build, tests and pack without editing public release markers.

PR/source verification must have no publishing credentials. Private publication is handled by the authorized separate controller after exact main-source qualification; public promotion requires the explicitly accepted release/dependency cohort and final stable qualification. Existing source-main shortcuts to public publication must be removed by the migration. Inventory alone activates no publishing or registry entry.

This initial inventory commit does not claim library test/coverage success, completed workflow migration, source-review approval, QA/UAT, human acceptance, package upload or deployment.

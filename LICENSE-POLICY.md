# License policy: FSRT

Status: **proposed transition; licensing counsel review is required before adoption**. This review-branch draft does not authorize changing the default-branch license, creating a release or tag, uploading a package, or replacing an existing distribution.

Proposed default: **MPL-2.0**. Classification: Public mathematical and scientific testbed. The complete unmodified standard license text is in `LICENSE`.

## Preserved MIT baseline

Default-branch review baseline: [`e8ffbb6660420b46977cfb336b23f825352d5257`](https://github.com/giasonpooni/Fluid-State-Reconstruction-Testbed/commit/e8ffbb6660420b46977cfb336b23f825352d5257). The published default branch remains MIT pending review.

The audited baseline is [`09a756dd9cdd3a9bb6cb14b5cd498f6259937ac2`](https://github.com/giasonpooni/Fluid-State-Reconstruction-Testbed/commit/09a756dd9cdd3a9bb6cb14b5cd498f6259937ac2), where the root license and package metadata declare MIT. Its original copyright and complete permission notice are copied byte-for-byte to `LICENSES/MIT-legacy.txt`.

Earlier copies received under MIT retain those terms; this proposal does not revoke, rewrite or retroactively replace that grant. Existing commits, tags, releases and distributed packages must remain intact. The legacy notice is retained as attribution and historical licensing evidence, not as an offer to apply MIT to all future additions.

The audit found no git tags or GitHub releases for this repository. This is an observation at the baseline, not a claim that no package or other copy has ever been distributed. Do not overwrite an existing package version under different terms; allocate an unused version before any package publication.

## Scope

After approval, MPL-2.0 is intended to cover project-owned source, tests, examples, build/configuration files and public documentation in this revision unless a file or directory carries separate terms. Documentation follows the source license; this proposal adds no separate Creative Commons grant. Mathematical facts and independent third-party rights are not relicensed by this policy.

Preserve all accurate existing copyright, patent, attribution and license notices. External dependencies keep their own licenses. Referenced or linked projects are not relicensed by changing this repository. A retained copy, generated record, third-party extract or vendor file must not be assigned new rights merely because it is present here.

## Review required before publication

- Confirm authority for project-owned contributions, including the relationship between Git author aliases and rights holders. Git authorship and automated co-author trailers are not proof of assignment or exclusive ownership.
- Confirm the scope and terms of any externally sourced material, preserve its notices, and record any exclusions before distribution.
- Review the complete standard license, its grants and obligations, and the proposed historical boundary. No custom changes are made to the standard license text.
- Keep package metadata, bundled license files and the README consistent, while preserving the provenance/version fields of historical scientific reports. No new physical-validation claim follows from this license proposal.

## Repository-specific boundaries

- `patches/daf/**` carries a patch for a separate DAF project. It is excluded from this proposed default-license transition; confirm its original contribution and upstream terms before redistributing it with changed notices.
- `data/daf/**` contains external NOAA/USGS response data and derived or synthetic DAF fixtures. Its existing source provenance and government-data notices remain unchanged; this policy does not claim ownership or grant MPL rights over those external data. See `data/daf/PROVENANCE.md` and `data/daf/manifest.json`.
- DAF, its separately vendored retrieval substrate, and the SHA-pinned optional JSPT dependency retain their own terms. They are not copied into FSRT by this proposal.
- Historical scientific reports keep their original recorded code/version/data provenance.

## Standard text source

- https://www.mozilla.org/media/MPL/2.0/index.txt
- Retrieved standard-text SHA-256: `3f3d9e0024b1921b067d6f7f88deb4a60cbe7a78e76c64e3f1d7fc3b779b9d04`.

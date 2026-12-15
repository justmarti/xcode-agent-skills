# Xcode skill history

Each entry compares local exports from the listed Xcode builds. A skill counts as new when its identifier first appears in the comparison. A content change takes precedence over a metadata change.

## Xcode 27.3

**[27C47](versions/27.3.json) · 15 skills** · Compared with [27.2 (27B52)](versions/27.2.json)

### Four additions

| Skill | A good first task |
| --- | --- |
| `foundation-models-specialist` | Generate a structured Swift value from a natural language request. |
| `macos-touch-gestures` | Make an AppKit control usable with touch while preserving mouse input. |
| `siri-app-integration` | Expose an app action and its entities to Siri. |
| `siri-evaluations` | Check which intent Siri picked and how it populated its parameters. |

### Three content updates

- **`device-interaction`** adds control over the hinge angle on supported foldable devices.
- **`modernize-tests`** reorganizes the migration workflow and explains how to preserve failure behavior when moving assertions to Swift Testing.
- **`xctrace`** expands the guidance for navigating Instruments tracks and covers Markdown reports for hang analysis.

### Eight metadata-only updates

The following skills changed how they describe when to use them. Their instructions and supporting files match the earlier export.

- `adopt-c-bounds-safety`
- `app-intents-specialist`
- `app-intents-whats-new-27`
- `app-resizability`
- `audit-xcode-security-settings`
- `building-document-based-swiftui-applications`
- `swiftui-specialist`
- `swiftui-whats-new-27`

## Xcode 27.2

**[27B52](versions/27.2.json) · 11 skills** · First recorded export in this repository.

## Reproduce the comparison

```sh
./scripts/xcode-skills --diff 27.2 27.3
```

Each [snapshot](versions/) records the Xcode version, build, skill names and two SHA-256 fingerprints per skill. One covers the top-level metadata fields in sorted order. Xcode can emit those fields in a different order each time. The other covers the instructions below the header and the relative paths and contents of every supporting file. File dates and permissions do not affect either fingerprint.

To inspect a new build, run `./scripts/xcode-skills --snapshot`. Save its JSON output as `versions/<version>.json` to compare it with a recorded version. Review the build number and the diff before committing the snapshot. Verify the files under `skills/` against the snapshot before publishing.

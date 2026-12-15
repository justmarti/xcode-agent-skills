# Xcode Agent Skills

Install Apple’s Xcode agent skills directly from GitHub for **Codex**, **Claude Code**, or any agent that reads `SKILL.md` files. **No Xcode installation required.**

**Xcode 27.3** · [Browse all 15 skills](skills/) · [Example prompts](#skill-catalog) · [4 new since 27.2](CHANGELOG.md#xcode-273) · [Compare versions](#compare-versions)

## Install from GitHub

With Node.js and Git installed, choose your agent below. These commands use the [Skills CLI](https://github.com/vercel-labs/skills) to install all 15 skills globally without prompting. Review the [skill files](skills/) first if you already have copies with the same names.

### Codex

```sh
npx -y skills add justmarti/xcode-agent-skills -g -a codex --skill '*' -y
```

### Claude Code

```sh
npx -y skills add justmarti/xcode-agent-skills -g -a claude-code --skill '*' -y
```

### Install one skill

Replace `swiftui-specialist` with any name from the [catalog](#skill-catalog). Use `-a claude-code` for Claude Code.

```sh
npx -y skills add justmarti/xcode-agent-skills -g -a codex --skill swiftui-specialist -y
```

### Install manually without Node.js or Git

[Download the ZIP](https://github.com/justmarti/xcode-agent-skills/archive/refs/heads/main.zip), unzip it and open `skills/`. Copy each folder you want, including its references and scripts, into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code.

### Try it

Try this in a new Codex session in a SwiftUI project.

> Use $swiftui-specialist to explain why editing one row refreshes the entire list. Point to the relevant code and suggest the smallest fix.

## Skill catalog

Each row pairs the exact skill name with a prompt you can adapt to your project. **New** marks additions in the 27.3 export.

### SwiftUI and app design

| Skill | Try asking |
| --- | --- |
| [`swiftui-specialist`](skills/swiftui-specialist/SKILL.md) | Why does the selected row lose its state when I sort this list? |
| [`swiftui-whats-new-27`](skills/swiftui-whats-new-27/SKILL.md) | Can I replace this custom drag-to-reorder implementation with a native API and keep support for older systems? |
| [`app-resizability`](skills/app-resizability/SKILL.md) | Find assumptions about screen width that break when I resize this window. |
| [`building-document-based-swiftui-applications`](skills/building-document-based-swiftui-applications/SKILL.md) | Trace how an edit reaches disk and identify where autosave could lose a change. |
| [`macos-touch-gestures`](skills/macos-touch-gestures/SKILL.md) **New** | Make the actions in this hover menu accessible by touch without changing mouse behavior. |

### Foundation Models, App Intents and Siri

| Skill | Try asking |
| --- | --- |
| [`foundation-models-specialist`](skills/foundation-models-specialist/SKILL.md) **New** | Turn a shopping note into a typed list with quantities. Handle unavailable models and missing quantities. |
| [`app-intents-specialist`](skills/app-intents-specialist/SKILL.md) | Let people choose one of their saved lists and add an item from Shortcuts. |
| [`app-intents-whats-new-27`](skills/app-intents-whats-new-27/SKILL.md) | Review this intent’s launch behavior and plan a migration from `openAppWhenRun`. |
| [`siri-app-integration`](skills/siri-app-integration/SKILL.md) **New** | Which parts of my existing App Intent would Siri need to create a reminder in a named list? |
| [`siri-evaluations`](skills/siri-evaluations/SKILL.md) **New** | Write an evaluation that distinguishes adding an item to a list from creating a new list. |

### Testing, performance and safety

| Skill | Try asking |
| --- | --- |
| [`modernize-tests`](skills/modernize-tests/SKILL.md) | Migrate these assertions to Swift Testing while preserving which failures stop the test. |
| [`device-interaction`](skills/device-interaction/SKILL.md) | Reproduce the clipped footer in the simulator at the largest text size and capture a screenshot. |
| [`xctrace`](skills/xctrace/SKILL.md) | Identify the busiest main-thread stack in this trace and explain how to verify a fix. |
| [`audit-xcode-security-settings`](skills/audit-xcode-security-settings/SKILL.md) | Compare the effective hardening settings in Debug and Release. Report differences before changing the project. |
| [`adopt-c-bounds-safety`](skills/adopt-c-bounds-safety/SKILL.md) | Check whether this C buffer’s length is measured in bytes or elements before annotating it. |

Some prompts require a simulator, a connected device, a trace file or agent access to Xcode tools. Installing a skill provides guidance. It does not configure those tools or grant permissions.

## Update from GitHub

Run your install command again to get the current files from GitHub. Back up any local edits first.

## Optional local export from Xcode

If you want the skills bundled with your own Xcode build, clone this repository and run the following commands from its root. This separate workflow uses Python 3.9+ and [Apple’s export command](https://developer.apple.com/documentation/xcode/extending-and-customizing-agents) on a Mac with Xcode 27.2 or 27.3. Use the same destination you chose at install time.

```sh
./xcode-skills --check --to ~/.agents/skills
./xcode-skills --update --to ~/.agents/skills
```

- **Check** previews changes without writing to the destination.
- **Install** is the default. It adds missing skills and leaves existing folders alone.
- **Update** also replaces a differing skill if its installed files match a [recorded export](versions/). It skips local edits, unrecognized copies and symlinked skills. It never removes skills absent from the new export.

If you switch to an older Xcode, `--update` can restore older versions. Check `xcodebuild -version` and the preview first. If you already grouped your skills in a subdirectory, point `--to` at that directory to avoid duplicates.

## Compare versions

See what changed between two recorded builds on any machine with Python 3.9+. This command reads the repository’s snapshots and works without Xcode.

```sh
./xcode-skills --diff 27.2 27.3
```

| Compared builds | Added | Content changed | Metadata only | Removed |
| --- | ---: | ---: | ---: | ---: |
| [27.2 → 27.3](CHANGELOG.md) | 4 | 3 | 8 | 0 |

See [how the comparison works](CHANGELOG.md#reproduce-the-comparison) to record another build. Run `python3 -m unittest discover -s tests` for the offline tests.

---

Independent project by [Martí Espinosa](https://github.com/justmarti). Apple provides the skills through Xcode under the [Xcode and Apple SDKs Agreement](https://www.apple.com/legal/sla/docs/xcode.pdf). This project is unaffiliated with Apple.

[Apple’s export guide](https://developer.apple.com/documentation/xcode/extending-and-customizing-agents) · [Codex skills](https://developers.openai.com/codex/skills/) · [Claude Code skills](https://code.claude.com/docs/en/skills)

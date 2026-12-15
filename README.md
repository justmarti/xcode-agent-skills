# Xcode Agent Skills

[![Xcode 27.3](https://img.shields.io/badge/Xcode-27.3-147EFB)](CHANGELOG.md)
[![15 skills](https://img.shields.io/badge/skills-15-555555)](skills/)

Apple’s built-in Xcode skills for Codex and Claude Code. Install directly from GitHub without Xcode.

## Installation

**Codex**

```sh
npx -y skills add justmarti/xcode-agent-skills -g -a codex --skill '*' -y
```

**Claude Code**

```sh
npx -y skills add justmarti/xcode-agent-skills -g -a claude-code --skill '*' -y
```

Replace `'*'` with a single skill name, such as `swiftui-specialist`, or [download the ZIP](https://github.com/justmarti/xcode-agent-skills/archive/refs/heads/main.zip).

## Available skills

| Skill | Focus |
| --- | --- |
| [`swiftui-specialist`](skills/swiftui-specialist/SKILL.md) | SwiftUI state, view identity and performance |
| [`swiftui-whats-new-27`](skills/swiftui-whats-new-27/SKILL.md) | New SwiftUI APIs and migration guidance |
| [`app-resizability`](skills/app-resizability/SKILL.md) | Adaptive layouts and resizable windows |
| [`building-document-based-swiftui-applications`](skills/building-document-based-swiftui-applications/SKILL.md) | Document editing, saving and export |
| [`macos-touch-gestures`](skills/macos-touch-gestures/SKILL.md) | Touch and mouse input on macOS |
| [`foundation-models-specialist`](skills/foundation-models-specialist/SKILL.md) | Language models, structured output and tool calling |
| [`app-intents-specialist`](skills/app-intents-specialist/SKILL.md) | App Intents, entities and Shortcuts |
| [`app-intents-whats-new-27`](skills/app-intents-whats-new-27/SKILL.md) | App Intents API changes and migrations |
| [`siri-app-integration`](skills/siri-app-integration/SKILL.md) | Exposing app actions to Siri |
| [`siri-evaluations`](skills/siri-evaluations/SKILL.md) | Testing Siri’s intent selection and parameters |
| [`modernize-tests`](skills/modernize-tests/SKILL.md) | Migration from XCTest to Swift Testing |
| [`device-interaction`](skills/device-interaction/SKILL.md) | UI checks on devices and simulators |
| [`xctrace`](skills/xctrace/SKILL.md) | Performance profiling with Instruments |
| [`audit-xcode-security-settings`](skills/audit-xcode-security-settings/SKILL.md) | Security reviews of Xcode build settings |
| [`adopt-c-bounds-safety`](skills/adopt-c-bounds-safety/SKILL.md) | Pointer bounds and memory safety in C |

## Updates

Rerun the install command to update your skills. See the [changelog](CHANGELOG.md) for changes between Xcode releases.

---

Independent project, unaffiliated with Apple. Skills are provided by Apple under the [Xcode and Apple SDKs Agreement](https://www.apple.com/legal/sla/docs/xcode.pdf).

# HarmonyOS 7 UI Design Skill

[简体中文](./README.md) · English

Use `harmony-ui-design` with a coding assistant to design a HarmonyOS screen, implement an interaction in an existing app, or review a screenshot for layout and readability issues.

The skill covers ArkTS / ArkUI, React for the web, Flutter, KMP / Compose Multiplatform, and KuiklyUI. It provides design guidance, tokens, and evaluation cases. You supply the project and its UI components. Most reference material and the original evaluation prompts are in Chinese.

## Get started

```sh
git clone https://github.com/helywin/harmony-ui-design.git
cd harmony-ui-design
```

Open the repository in a coding assistant that supports Agent Skills. Select `$harmony-ui-design` if your assistant supports that syntax. You can also ask it to read [SKILL.md](./.agents/skills/harmony-ui-design/SKILL.md) before describing your task.

**To use the skill in another project**, give the assistant access to both directories and provide the full path to `.agents/skills/harmony-ui-design/SKILL.md`. If several copies of the skill are installed, ask the assistant to confirm which file it opened.

Keep this repository intact. Copying just the skill folder leaves out the design tokens, fonts, icons, and source documents it references. You can use the skill without running any Python scripts.

## Try a prompt

**Tune the spacing inside a card**

> Use $harmony-ui-design to review this trip card. The text looks too far from the edge, and the bookmark icon sits too far to the left. Calculate the available text width and suggest new dimensions.

On a 360 vp phone, a 16 vp page margin on each side leaves a 328 vp card. With 16 vp of padding on both sides, a text card has 296 vp for the copy. A thumbnail takes up part of that width, while a settings row may already supply its own padding. See [how to choose card padding](./.agents/skills/harmony-ui-design/references/philosophy.md#怎样决定卡片内边距).

![A course screen with 16 vp page margins and text card padding, 12 vp between cards and 12 vp between the thumbnail and text](./.agents/skills/harmony-ui-design/assets/card-spacing.svg)

**Design a screen**

> Use $harmony-ui-design to design a photo gallery. Show a grid on phones and a grid with a preview on tablets. Explain how the app keeps the selected photo and scroll position when the window changes size.

**Implement an interaction**

> Use $harmony-ui-design to update search in this React app. Open full-screen search from the search field and return with Escape. Keep the existing theme, support keyboard navigation and reduced motion, and run the interaction. Tell me what you tested.

**Review an existing UI**

> Use $harmony-ui-design to review these two dark-mode screenshots. Point out text or icons that are hard to read. Separate requirements from recommendations. Leave the code unchanged.

Include the current UI, device, window size, and input method when you have them. Screenshots help assess appearance. Transitions, focus, and touch behavior need evidence from a running app.

## Find a design rule

| Topic | References |
|---|---|
| Colors, typography, corners, spacing, and breakpoints | [Visual foundations](./.agents/skills/harmony-ui-design/references/visual-foundations.md) · [Design tokens](./tokens/README.md) |
| Where to use Immersive Light and how it falls back | [Materials and interaction](./.agents/skills/harmony-ui-design/references/immersive-light.md) · [Optical parameters](./tokens/immersive-light.spec.json) |
| Component states, adaptive layouts, and platform equivalents | [42 components](./.agents/skills/harmony-ui-design/references/components.md) · [Layouts and devices](./.agents/skills/harmony-ui-design/references/layout-and-devices.md) · [Framework mappings](./.agents/skills/harmony-ui-design/references/cross-framework-bridge.md) |
| Transitions, focus, large text, and system features | [Motion and input](./.agents/skills/harmony-ui-design/references/motion-and-hmi.md) · [System features](./.agents/skills/harmony-ui-design/references/system-features.md) · [UX checklist](./.agents/skills/harmony-ui-design/references/ux-audit-rubric.md) |
| Huawei documentation, fonts, and icons | [Index of 197 documents](./docs/INDEX.md) · [Resource inventory and downloads](./resources/README.md) |

This is an independently maintained collection. The indexes list sources and archive dates. Some illustrations still load from the web. The optical specification lists native parameters and web approximations separately. Verify the result on your target device.

## Check a change

Run these commands from the repository root with Python 3.10 or later. Both use only the standard library.

```sh
python -X utf8 scripts/validate_skill.py
python -X utf8 scripts/run_eval.py --check-skill
```

The first command checks files, links, resources, and selected token values. The second checks keyword coverage across 34 cases. To evaluate an assistant, export the original requests without the answer checklists.

```sh
python -X utf8 scripts/run_eval.py --export-prompts evals/runs/tmp/prompts --blind
```

Ask the assistant to answer each request. Save the responses in `evals/runs/tmp/answers/` with the same filenames as the prompts, then run the scorer.

```sh
python -X utf8 scripts/run_eval.py --score evals/runs/tmp/answers
```

The scorer matches phrases, so English answers to Chinese prompts can miss expected terms. Review the answers in context. The [evaluation guide](./evals/README.md) and [rubric](./evals/rubric.md) explain how to check interactions, rendered output, and native behavior separately.

<details>
<summary>Maintain the archive</summary>

These optional commands require a network connection.

- `python -X utf8 scripts/sync_docs.py` refreshes the guides, technical documents, index, and manifest.
- `python -X utf8 scripts/sync_resources.py --list` lists the current resource catalog. See the [resource guide](./resources/README.md) for downloads by category.
- `python -X utf8 scripts/download_doc_images.py` caches illustrations. Adding `--rewrite` changes Markdown links to point to the local image directory, which Git ignores.

</details>

# Full Stack Instagram DaVinci Resolve Editing Pack

**An installable agent skill for short-form video editing in DaVinci Resolve.**

Turn a creative brief, selected footage and an approved soundtrack into a structured editing workflow: story selection, music synchronization, motion and effects, sound design, colour grading and quality assurance. The pack gives a compatible AI agent reusable editorial instructions and execution rules rather than a collection of one-off prompts.

> **Release status:** Community review edition. Redistribution clearance is pending; this archive is not yet approved for public distribution.

## Editing capabilities

| Style | Creative direction |
| --- | --- |
| Simplisto | Clean, music-led lifestyle reels with deliberate cuts and motion accents. |
| Montage | Rhythmic photo sequences, layered compositions and layout changes. |
| Vintage | Natural digicam diaries or VHS-inspired camcorder treatments. |
| Complexo | Advanced narrative and music-led edits with coordinated effects and selective typography. |

The review edition includes 27 technique cards, an effect router, story and cinematography guidance, audio mixing, colour matching, an execution contract and a local output scanner. Technique cards describe intended treatments; they do not independently implement Resolve effects.

## Quick start

### Requirements

- Python 3.8 or later for the installer.
- An agent that supports local `SKILL.md` skills and terminal access.
- DaVinci Resolve and a separately configured compatible Resolve bridge for live editing.
- FFmpeg and ffprobe for optional local media inspection, as applicable.
- Footage, music and sound effects you are authorized to use.

### Install

Extract the distribution and open a terminal in the directory containing `install.py`:

```sh
python3 install.py
```

The default destination is `~/.agents/skills/instagram-resolve-editing`. If your agent uses a different discovery directory:

```sh
python3 install.py --skills-dir /path/to/skills
```

Restart your agent and confirm that the skill is discovered. The installer refuses to overwrite an existing installation and does not download dependencies or configure Resolve.

### Invoke the skill

In a compatible agent that supports dollar-prefixed skill invocation:

```text
$instagram-resolve-editing
Create a 15-second Simplisto reel from my selected clips.
Use my supplied soundtrack, 9:16 framing and a duplicate timeline.
Preserve original media and report unsupported effects.
```

For other hosts, use their documented skill invocation mechanism. Supply the project, selected footage or timeline, approved soundtrack, target duration and aspect ratio.

## How it works

```mermaid
flowchart TD
    A[Creative brief and selects] --> B[Capability preflight]
    B --> C[Style and story selection]
    C --> D[Music cue map and edit decision list]
    D --> E[Supported Resolve timeline operations]
    E --> F[Mix and colour when supported]
    F --> G[Quality checks and delivery report]
```

The agent loads the master skill and only the relevant style and technique references. It checks the bridge and project before editing, uses a new or duplicate timeline, preserves source media, and stops on required operations that are unavailable. When live access is missing, it can produce an edit plan instead of claiming to have executed an edit.

## Integration and verification

| Component | Status |
| --- | --- |
| Standalone installer | Tested in an isolated Linux directory; see [installation test](INSTALL-TEST.md). |
| Basic timeline cuts and animated zoom | Previously tested in the original development environment; not independently retested in this edition. |
| Variable retiming, advanced transitions, grading and mixing automation | Documented; live capability must be checked before use. |
| macOS / Windows installation and agent discovery | Not independently verified for this edition. |
| Complete live editing pipeline | Combined validation pending. |

The skill is not a standalone video editor, Resolve plugin, or bundled bridge. It does not guarantee that every documented effect is available in every Resolve edition or integration. See [execution contract](references/execution.md) for verification requirements.

## Repository layout

```text
SKILL.md                 Agent entry point
install.py               Standalone skill installer
references/
  styles/                Four editorial profiles
  effects/               27 technique cards and shared rules
  effect-router.md       Technique selection
  execution.md           Integration and verification contract
  story.md               Story and cinematography
  community-colour-v1.md Colour workflow
  community-mix-v1/      Sound workflow and eight WAV effects
  community-review-v1.md Quality assurance
scripts/
  scan_output.py         Local technical output inspection
```

## Documentation and contributions

See [installation](INSTALLATION.md), [dependencies](DEPENDENCIES.md), [contribution guidelines](CONTRIBUTING.md) and [release review](RELEASE-REVIEW.md). Contributions should identify their provenance, preserve non-destructive editing defaults and distinguish documented techniques from verified execution. Do not submit private footage, credentials or media without redistribution permission.

## Licensing and acknowledgements

The proposed licence for independently authored project material is MIT, pending maintainer approval and provenance clearance. External skills, proprietary software and media retain their respective terms. No third-party binaries are bundled. Eight maintainer-owned WAV effects are included under CC0 1.0; see the audio notice. The audio demonstration is excluded. The technique cards remain under review; do not redistribute this archive until clearance is complete.

DaVinci Resolve is a product of Blackmagic Design. Instagram is a product of Meta. This independent community project is not affiliated with or endorsed by either company.

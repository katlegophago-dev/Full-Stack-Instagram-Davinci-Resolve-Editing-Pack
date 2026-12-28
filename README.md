# Full Stack Instagram DaVinci Resolve Editing Pack

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Audio](https://img.shields.io/badge/Audio-CC0_1.0-green.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Status](https://img.shields.io/badge/Status-Community_Preview-orange.svg)

An open-source, installable agent skill for professional Instagram Reels and short-form video production in DaVinci Resolve.

Built around a modular editing architecture, the pack combines creative direction, storytelling, technical execution, sound engineering, colour grading and quality assurance into a unified editing system.

## Features

- Four dedicated editing styles
- 27 specialised editing technique cards
- Music synchronisation and rhythmic cutting
- Speed ramping and variable retiming workflows
- Transitions and visual effects
- Motion and typography workflows
- Storytelling and cinematography
- Colour grading and shot matching
- Sound engineering and audio mixing
- Eight original royalty-free sound effects
- Non-destructive editing workflows
- Quality assurance and technical output inspection
- Standalone installation script

## Editing Styles

| Style | Description |
|---|---|
| **Simplisto** | Clean, intentional, music-driven lifestyle editing. |
| **Complexo** | Advanced editing with layered effects, motion and storytelling. |
| **Vintage** | Nostalgic digicam, camcorder and VHS-inspired aesthetics. |
| **Montage** | Rhythmic photo sequences, collages and layered visual compositions. |

## How It Works

The editing pack provides compatible agents with a structured editorial framework rather than isolated prompts.

1. Analyse the creative brief and available footage.
2. Verify available editing capabilities.
3. Select an appropriate editing style.
4. Develop the story, pacing and music cue map.
5. Execute supported timeline operations.
6. Apply supported visual effects, colour and sound treatments.
7. Perform quality assurance and report results.

The workflow prioritises source-media preservation, duplicate timelines and verified execution.

## Requirements

- DaVinci Resolve
- Python 3.8 or later
- An agent supporting local `SKILL.md` skills
- A compatible DaVinci Resolve integration for live editing
- FFmpeg and ffprobe for optional media inspection

## Installation

Clone the repository:

```bash
git clone https://github.com/katlegophago-dev/Full-Stack-Instagram-Davinci-Resolve-Editing-Pack.git
```

Navigate to the skill directory:

```bash
cd Full-Stack-Instagram-Davinci-Resolve-Editing-Pack/instagram-resolve-editing
```

Run the installer:

```bash
python3 install.py
```

The default installation directory is:

```text
~/.agents/skills/instagram-resolve-editing
```

Restart your compatible agent after installation.

## Usage

For agents supporting dollar-prefixed skill invocation:

```text
$instagram-resolve-editing
```

Example editing brief:

```text
Create a 15-second Simplisto Instagram Reel.

Use the selected footage and supplied soundtrack.
Synchronise cuts with the music.
Maintain a 9:16 aspect ratio.
Preserve the original timeline.
Verify the final output.
```

Other compatible agents may use different skill invocation methods.

## Repository Structure

```text
instagram-resolve-editing/
├── SKILL.md
├── install.py
├── README.md
├── INSTALLATION.md
├── DEPENDENCIES.md
├── CONTRIBUTING.md
├── references/
│   ├── styles/
│   ├── effects/
│   ├── effect-router.md
│   ├── execution.md
│   ├── story.md
│   ├── community-colour-v1.md
│   ├── community-mix-v1/
│   └── community-review-v1.md
└── scripts/
    └── scan_output.py
```

## Included Sound Effects

Eight original sound effects are included under CC0 1.0 Universal:

- Camera Flash
- Charge
- Click
- FOCUS
- Glitch
- Jolt Build Up
- Riser
- Whoosh

These assets may be used in personal and commercial productions without requiring attribution.

## Project Status

The project is currently in its community preview stage.

Basic timeline editing has been successfully demonstrated in the original development environment. Advanced effects, cross-platform compatibility and complete end-to-end execution remain subject to further testing.

The editing pack is not a standalone video editor or a replacement for DaVinci Resolve. Execution capabilities depend on the installed editing integration.

Technique provenance and redistribution clearance remain under review.

## Documentation

- [Installation Guide](instagram-resolve-editing/INSTALLATION.md)
- [Dependencies](instagram-resolve-editing/DEPENDENCIES.md)
- [Contribution Guidelines](instagram-resolve-editing/CONTRIBUTING.md)
- [Project Provenance](PROVENANCE.md)
- [Third-Party Notices](THIRD_PARTY_NOTICES.md)

## Contributing

Contributions are welcome in areas including:

- Editing techniques
- DaVinci Resolve integrations
- Workflow optimisation
- Cross-platform compatibility
- Sound design
- Documentation
- Testing and quality assurance

Please identify the provenance of contributed materials and distinguish documented techniques from verified execution capabilities.

## Roadmap

- Expanded DaVinci Resolve integration
- Advanced transition execution
- Improved automated colour grading
- Enhanced audio synchronisation
- Cross-platform installation testing
- Expanded editing technique library
- End-to-end editing benchmarks
- Community-contributed editing styles

## Licensing

- Original project material: [MIT License](LICENSE)
- Original sound effects: [CC0 1.0 Universal](AUDIO-LICENSE.md)
- External dependencies: [Respective upstream licences](THIRD_PARTY_NOTICES.md)

Third-party materials retain their respective rights and licensing conditions.

## Maintainer

Developed and maintained by [Katlego Phago](https://github.com/katlegophago-dev).

## Disclaimer

This is an independent open-source community project. It is not affiliated with, sponsored by or endorsed by Blackmagic Design, Meta, Instagram or OpenAI.

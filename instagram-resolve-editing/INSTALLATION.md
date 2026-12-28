# Installation (private review edition)

Requires Python 3.8 or later. Extract the ZIP, enter the `instagram-resolve-editing` directory, then run:

```sh
python3 install.py
```

Default destination: `~/.agents/skills/instagram-resolve-editing`. For a different compatible agent discovery directory, use `python3 install.py --skills-dir /path/to/skills`. On Windows use `py -3 install.py` if needed. Confirm the discovery directory with your agent documentation. Restart the agent and request `$instagram-resolve-editing` (where supported).

The installer copies only SKILL.md, references and scripts. It refuses to overwrite existing installations and does not download software, install a bridge, change Resolve or transfer media. For removal, delete only the installed skill directory after checking it contains no personal additions.

Live editing requires separately installed DaVinci Resolve and a compatible bridge. Verify active project, timeline and supported operations before editing. Optional scanner requires Python and FFmpeg/ffprobe as applicable.

This package remains for private review pending licensing clearance. Installation does not prove live Resolve functionality.

# Resolve execution, evidence and combined test contract

## Safe execution and capability classification

Use the user’s established local terminal workflow for Resolve Free on Mac and the existing Resolve AI Bridge for native timeline access. Apply the [master’s terminal-first production rules](../SKILL.md#0-terminal-first-production-rules) before any project changes. Preflight once with resolve_status when using the live bridge. Confirm the required exact operations against the active project and intended timeline, and cache relevant capability results for the session. API presence alone does not prove execution.

When the user supplies a timeline of trimmed selects, read its ranges once and duplicate it for editing. Plan the frame-aligned edits as one batch. Use stable IDs and keep review and edits within the approved source windows. When there is no active timeline, use a fresh working timeline. Verify the batch against the plan, and verify any later duration change at the affected boundaries. Never delete clips or start a render without explicit permission.

Report the first unexpected result or meaningful increase in time or calls in the active conversation, before any retry or workaround. State the result, last verified state and proposed in-scope correction or decision needed. A setup, connection, relink, import, permission, required capability or save failure stops the pass immediately. Give the smallest prerequisite and wait for the user’s direction. Treat any repair as a separate task that the user must request. During production, avoid UI fallback, another import attempt, additional diagnostic calls or a bridge restart after the failure.

| Operation family | Evidence as of consolidation (28 Dec 2026) | Rule |
| --- | --- | --- |
| Native duplicate/cut/gap-free basic sequence | Prior 12-second ten-shot test with original audio | Verify new timeline and frame boundaries every job. |
| Animated zoom | Prior duplicate test created a zoom, visually too subtle in earlier study | Verify keyframes and visible motion in actual output. Review stronger justified move. |
| Variable retime, whip/transition editing, stabilisation | Recipes; earlier test skipped ramp and transition operations | Need live trial/readback and visible result; distinguish constant rate vs ramp. |
| Independent photo layers and layout | Recipes and bridge tool descriptions, not tested as a complete form | Verify actual image placement, canvas, overlap and editable clips. |
| Fusion tracking/masks/advanced effects | Recipe-level evidence only | Inspect shared Fusion chain before/after; confirm native support, dependencies and composited frames. |
| Mixing/automation | 8 supplied WAVs verified; offsets measured; demo auditioned in mono | Live track placement, independent routing, balance and gain automation still need test and audition. |
| Grading | Decision guide; global CDL controls may be available | Confirm signal/colour-management and actual readback; no assumption of node/mask/HDR automation. |
| Self-evaluation | Rubric and local file scan | Objective scans detect candidates only. Judge creative quality and final audio visually/aurally. |

Record each required operation as verified in this session / verified prior in equivalent environment / available but untested / manual-only / unavailable. Do not auto-execute #16/#17. For unsupported operations, propose native clean equivalent, exact manual instruction or leave pending. If an essential effect cannot be implemented, stop before irreversible or costly work. Do not mislabel approximations. Inspect timeline after duration-changing operations, confirm source handles, clip boundaries, music alignment and no accidental gaps. Keep original untouched, editable layers intact and isolated audio tracks.

## Local output scan

The included read-only helper uses installed FFmpeg/ffprobe and Python 3. Run it only on a local authorized **existing** output file, not as authorization to export.

```sh

```

It probes stream metadata; decodes selected first video/audio stream(s) to null for errors, candidate black/frozen video, candidate silence, integrated loudness and true peak where supported. It does not modify the input or send it anywhere. One video/audio stream only; inspect extra streams separately when relevant. Missing tools or filter/measurement errors are unverified, not a pass. Review candidates against intended holds, dark scenes, margins, actual cut and audible silence; no universal technical thresholds. Decode errors block clean delivery, while thresholds merely flag review. True peak ceiling of −1 dBTP is provisional; match actual brief. Metering cannot detect emotional quality, wrong song, precise music sync, intelligibility, track balance, unsafe flashing, visual crop or a bad grade. Those need output review. Don't render an extra version solely for scanning without approval.

## Combined acceptance test — not executed yet

the user said to test everything together after consolidation. Confirm chosen authorized track and footage/photos, target frame rate/aspect/platform, render approval and expected outputs. Then use disposable duplicate/new test timelines. No test using someone else's music fetched from the internet. Keep original and existing test intact.

| Test | What must be evident |
| --- | --- |
| Simplisto | Curation beyond chronological order; contrast and payoff; real visible animated push-in, movement match and variable ramp when suitable. Verify actual curve, no static substitute. |
| Montage | Independent editable stills on clean canvas, correct aspect/positions and intentional stack/reset or grid timed to the song. |
| Vintage Normal and VHS | Distinct balanced and tape/digicam variants; still/live match, preserved natural reaction and consistent protected faces. |
| Complexo | Coherent phrase-based sequence, at least one genuinely advanced supported composite or typography effect, deliberate speed and sound with meaningful rhythm; preserve speech if tested. |
| Cross-cutting audio | All eight WAVs preflight; select only justified effects and place their measured anchor; verify editable tracks, user-chosen continuous song, speech protection and encoded meter/audition. Do not force all eight into the creative sequence. |
| Cross-cutting grade | Compare matched shots of independent lighting/camera groups, preserve source interpretation/skin, deliberate look and actual playback/readback. |
| Cross-cutting review | Run local scanner on approved export(s), watch/listen, timecode faults, one useful revision/recheck, score full evidence with rubric, record unsupported operations. |

Use short proof lengths and one plan/review pass per form; no quota of effects or automatic extra versions. Confirm actual execution, direct audition/visual evidence, then the user’s creative sign-off. Log technique IDs, versions, tool/readback and output evidence separately; any untested card remains documented only. The master is ready to train and test, not proof of autonomous professional delivery. Stop if gate fails instead of spending allowance repeatedly.

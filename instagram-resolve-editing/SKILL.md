---
name: instagram-resolve-editing
description: Plan, execute and self-review the user’s community edits in DaVinci Resolve Free using the four house forms (Simplisto, Montage, Vintage Normal/VHS, Complexo), story selection, effect planning, supplied SFX and approved song, colour matching, and quality checks. Work from the user’s selects through the local terminal and stop at the first non-editing blocker. Use for Community editing, reference learning, video/photo montage, grading, mixing or evaluating Community drafts.
---

# Community Editing — consolidated master

Treat the four forms as distinct editorial languages, not a generic short-form template. the user directs the creative brief and always chooses the song. Never source, generate, substitute or select music on their behalf. Use only authorized media and preserve source files, existing timelines, grades and audio. Explicit directions override creative defaults; technical safety, honest verification, and supported operations are mandatory.

## 0. Terminal-first production rules

These rules apply to all four forms and take precedence over the references.

- **Use the local terminal for editing.** Run the established local workflow through the terminal, using DaVinci Resolve Free and the existing Resolve AI Bridge for native timeline work when needed. the user gives the brief and feedback in the active conversation. Use one preflight to check the required operations, including exact trims, timeline format, audio placement and saving when they are part of the brief. Use one planned edit pass and one readback. A fresh timeline is the working preview when the project has no original timeline.
- **Communicate as soon as the work goes off plan.** Send a brief update in the active conversation when an operation returns an unexpected result, the picture or sound misses the agreed brief, verification is unavailable, or the time or calls start expanding beyond the plan. Send it before a retry, workaround, method change or further costly processing. State what went wrong, what was last verified and what decision or action is needed. For a direct editorial issue, state the in-scope correction before proceeding. For a non-editing issue, stop under the next rule and wait for the user’s direction. Routine creative decisions do not require approval.
- **Stop at the first issue outside the edit.** A connection, setup, dependency, permission, import or relink failure, unavailable required capability, or save failure ends the editing pass immediately. State the concrete blocker, the last confirmed state and the smallest prerequisite for resuming. Troubleshoot only when the user explicitly asks for that as a separate task. During an edit, do not switch to desktop automation, try another import, restart the bridge, install anything, or keep probing after a blocker. Direct editorial choices such as shot order, timing, transition trims, framing and sound balance remain part of the edit.
- **Use the supplied selects timeline when available.** the user places their pre-trimmed selects on one timeline in any order. Read its clip list and source ranges once and use a duplicate for the edit. Reorder and trim shorter within the selected ranges, and keep original action sound where it carries the moment. Trimmed files and exact in/out ranges are also valid. Review only the authorized windows and use the minimum picture and sound sampling needed to make the cut. Avoid repeated contact sheets, frame requests, playback or transcription. Ask for a select or exact range before reviewing a full-length source. Follow the brief’s duration, including a cap of 20 seconds or less whenever requested.

## 1. Select the form

| Form | Default | What to load |
| --- | --- | --- |
| Simplisto | Clean, music-led lifestyle reel; 9:16, usually 10–20s; strong curation, motion matches, real speed changes and visible animated zooms where motivated. | [Profile](references/styles/simplisto.md) |
| Montage | Photo replacement and layered white-canvas compositions, rhythmic layout events, clean stills. | [Profile](references/styles/montage.md) |
| Vintage | Natural digicam diary (Normal) or camcorder/tape (VHS); preserve spontaneous human moments. | [Profile](references/styles/vintage.md) |
| Complexo | High-craft music-led or narrative opening; generally widescreen unless requested otherwise; coordinated effects and selective typography. | [Profile](references/styles/complexo.md) |

Ask which form only if unspecified and materially ambiguous; ask which Vintage variant if unclear. Use the selected profile only.  No automatic hybridisation.  For a new style, extract observable evidence, distinguish measurements from interpretation, preserve authorial identity, and record test results before changing the master.

## 2. One production pass

1. **Gate.** Confirm the terminal route and required capabilities before creating a timeline. For a live native edit use one resolve_status preflight, then inspect the intended project, media pool and any active timeline as needed. Use stable media and timeline item IDs. If setup or any later non-editing step fails, apply section 0 immediately. See [execution and combined test contract](references/execution.md).
2. **Brief.** Confirm the supplied selects, chosen song/section, output aspect, duration, protected moments and existing locks. If a required song is missing, request it. Visual-only planning may use provisional timing. No invented beats, dialogue, metadata, captions or story. Preserve all locked domains.
3. **Curation and story.** Review the supplied selects once using metadata, contact sheets and available playback within the approved ranges. [Story and cinematography](references/story.md) establishes a visual promise, opening, varied body and payoff. Choose order by action, association or contrast. Keep truthful continuity and retain the action or reaction that made each select useful. Compare opening ideas on paper before committing.
4. **Music and cue map.** Decode the selected authorized track once. Mark actual entrances, downbeats, fills, breaks, accents, rests and protected speech. Work backward from the physical visual impact/reveal to the beginning of motion. Retain music continuity and verified source offset. Signal analysis is not audition. Save one frame-aligned decision list and reuse cue map unless the source changes.
5. **Clean cut then effects.** Read [effect router V2](references/effect-router.md) and only independently cleared techniques that match the footage. Its F/C/B/M priorities supersede old effect caps and frequency suggestions; no automatic quotas. Preview clean cut, compare with justified effects. For Simplisto, actively seek visible animated zoom, stabilization, real retime and movement matches where the footage supports them. For Montage lay out independent photos. For Vintage protect natural voices and moments; for Complexo coordinate layers around a single foreground event. Keep #16/#17 manual-review-only; no unsafe repeated flashes. A static crop is not animated zoom, and constant speed is not variable ramp.
6. **Mix.** When audio is in scope read [mixing guide](references/community-mix-v1/mixing.md); select from the bundled SFX in `references/community-mix-v1/SFX/` or user-supplied licensed audio. Use actual offsets, speed/trim, sound foreground and recovery. Compare music alone vs added accents. Prioritize speech. Keep speech, production, song and SFX independently editable. Leave timed instructions for unsupported audio automation. Melody and song selection stay with the user.
7. **Grade.** When grading is in scope read [colour guide](references/community-colour-v1.md). In the same source review group camera/lighting, verify colour management and protect skin, white canvas and highlights. Balance then match then style. No guessed HDR transform or grade reset; only supported readback/write operations. Existing grades and look locks take priority.
8. **Execute.** Build through the terminal in a fresh or duplicate timeline. Preview the plan before writing, preserve frame alignment, handles within the approved source ranges and independent layers, and verify the edit with one readback after the batch. Recheck the affected timing after any editorial revision. Use a supported simpler treatment for an optional creative effect if it serves the cut. An unavailable required operation or any non-editing failure triggers section 0. Ask before deleting clips or starting a render. No new dependency installation, external scripts, cloud uploads or paid APIs without explicit permission.
9. **Review and deliver.** Use [self-evaluation](references/community-review-v1.md). Check structural integrity, playback and creative accuracy. Inspect the opening, payoff, transitions and sound joins. Run [local technical scan](references/execution.md#local-output-scan) only on an existing approved export. Make one targeted editorial revision if useful and recheck the affected sections. Confirm that the timeline saved before calling it delivered. A save failure triggers section 0. State what was executed and what remains unverified, including any mix you could not audition.

## 3. Decision ledger

Use one compact plan (frames use the actual timeline fps; source ranges use their own fps/timebase). Compute duration, handles and collisions deterministically. A row can describe a group of interchangeable accents rather than repeat every frame.

| Source and in/out | Record frames | Story function | Actual cue & target frame | Picture treatment/card & fallback | Audio (source offset/gain/recovery) | Grade group | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |

Keep a metadata header: project/timeline, source paths, chosen song/range and cue evidence, frame rate, aspect/platform, approval scope, required operations, capability status. Retain protected moments. Reuse on revisions; revalidate downstream timing when a cut or retime changes duration. Do not require the user to approve each routine choice.

## 4. Efficient operation and learning

- Load this master + one profile + story as required + current router + selected cards + scoped finishing guides. Never read every source repository or all 27 recipes for one edit.


- Learning: when the user approves a change, propose a specific style rule and evidence; update the relevant profile or card with versioned backup, not unrelated guidance. Proven execution and creative approval are separate.
- Before claiming production readiness, complete the combined tests in [execution](references/execution.md). All 27 techniques have documented recipes; do not label them live-tested solely because the skill is installed. The earlier basic-cut and animated-zoom tests do not prove variable ramps, complex transitions, grade automation, mixing or the whole pipeline.

# Community • Mixing guide
27 December 2026 · Working defaults for Resolve Free · Version 1

the user chooses the song and the section if specified. Preserve the original track and footage. Ask for the track or a cue if missing. Leave the choice with the user. Keep picture, music, production sound and effects independently editable.

## Choose the foreground

| Form | What leads | First mix decision |
| --- | --- | --- |
| Simplisto | Song and visible action | Try the song alone. Let the real engine start or plate impact break through once. Use Whoosh only if the pan needs help. |
| Montage | Rhythm of the photographs | Treat a run as one gesture. Click on selected swaps, then leave a gap before Camera Flash on the hero. |
| Vintage | Candid voices, room sound and music | Keep the laugh and the surrounding air. Use FOCUS before a digicam still. Leave continuous VHS footage free of camera beeps. |
| Complexo | Whichever event carries the phrase | End Riser before the reveal. Choose Jolt for body weight or Charge for a bright detail. Separate those events if both matter. |
| Talking section in any form | Intelligible speech | Protect first consonants, breaths and the end of the reaction. Restore the music after the thought finishes. |

## One pass per song section

1. Mark the entry, lyric or gesture to protect, fills, rests, main landing and exit. Save cue times with the track version and source range. Reuse until the audio or range changes.
2. Test genre cues against the recording. In amapiano check whether the log drum answers the downbeat. In private piano and Afro-house follow gradual changes in texture. In Afrobeats leave space for vocal responses. In hip-hop protect punchlines and ad-libs. For R&B let held notes resolve. Skip any cue the recording does not support.
3. Log each decision as picture time, foreground, sound file, source offset, speed, gain change, return time and reason. Read only the matching sound row below. Keep a clean version for comparison.

## Mix on a duplicate

- Start with separate music, speech, location and effects tracks. Check channel mapping for one-sided or duplicate sound before touching levels. Preserve stereo movement. Never process the whole song with a dialogue cleanup chain.
- Start at normal music level. When an important hit disappears, try a 1–3 dB music dip lasting about 150 ms around it. Compare at equal playback level. Remove the dip if it pulls attention from the beat. Skip automatic ducking on routine cuts and repetitive percussion.
- For speech, try lowering music 4–8 dB from its current level, starting 80–150 ms before the first syllable. Hold across brief pauses and restore over 250–500 ms. Adjust by ear for the actual voices. If lyrics compete, use a quieter section of the chosen track when permitted or lower it further. Keep music continuous through dialogue cuts.
- If speech is uneven, adjust clip gain before trying gentle 2:1 compression. Apply a high-pass filter only for audible rumble, checking for lost body. Blend room tone at difficult joins with a short crossfade and listen for missing syllables.
- At a crowded reveal, mute redundant layers before adding processing. Let the music carry the low end if the kick already hits. For a deliberate stop, dip music alone first so the transition tail survives.
- Use the active Resolve AI Bridge only for verified operations. The separate resolve-audio server tools are not assumed available. Leave exact gain and timing notes for unsupported automation. No direct database changes.

## Acceptance test

Compare the clean and mixed versions at similar perceived level. Check dialogue, first and last frames, cuts and loudest overlap in stereo and mono. Listen on a phone when available. Measure integrated loudness and true peak on the final encoded export against its delivery brief. A provisional ceiling of −1 dBTP is a starting point. Check again after encoding. Reject clipping, lost words, unintended gaps and audible pumping.


## Bundled sound effects

Use the eight WAV files in `SFX/` beside this guide, or user-supplied licensed alternatives. Resolve paths relative to this guide. Verify actual cue offsets after trimming or retiming.

| What happens on screen | Choose | Where the sound lands at normal speed | When to change it |
| --- | --- | --- | --- |
| A photo replaces another or the last tile snaps in (#11, #26) | Click | Place the second mechanical tick at the swap, about 0.06 s in. | For tight runs try 1.2×. Accent selected swaps and leave the rest to the beat. |
| A moving face sharpens or the camera acquires a subject (#05) | FOCUS | The short high beep starts about 0.03 s in. | Use normal speed. A digital zoom alone rarely needs a focus beep. |
| A picture is taken or a live shot freezes (#06) | Camera Flash | Centre the shutter on the frozen frame, about 0.27 s in. | Keep forward for capture. A reversed shutter suggests undoing a photo, so reserve it for a deliberate rewind. |
| The camera sweeps across a cut (#12) | Whoosh | Place the air rush at the fastest crossing, about 0.97 s in. | Try 1.5× for a fast whip. Reverse a trimmed sweep for a pullback (#22). Keep ordinary pans quiet. |
| A body, vehicle or object accelerates past the camera (#13) | Jolt Build Up | The rough low flutter crests around 0.60 s. Place it on the physical pass. | Use 1.25× for a short burst or 0.8× for a heavy, slow pass. Use the real engine first if it sounds good. |
| A sequence builds towards a change of scene | Riser | The swell crests at 1.71 s and stops near 1.77 s. Put the stop just before the reveal. | Reverse only the active swell for tension draining away. Skip it when the music already builds strongly. |
| A badge, title or polished detail comes into view (#01, #19) | Charge | The bright metallic ping hits about 0.18 s in. Let the shimmer trail behind the reveal. | For anticipation, reverse only 0.19–1.25 s of the tail. Avoid a second bright hit over a cymbal. |
| An image breaks up or a digital title scrambles (#08, #27) | Glitch | Start the first tick with the break. Its main squeal occupies roughly 0.19–0.27 s. | Try 0.8× for a longer interruption. For a clean title that simply locks into place, choose Charge. |

**At a tie**, use the camera movement for Whoosh, physical force for Jolt and anticipation for Riser. Choose Click for layout, FOCUS for acquisition and Camera Flash for capture. If two sounds describe the same moment, keep the clearer one. Match playback loudness before comparing. Protect speech and check the transition with and without the added layer.

**Timing.** Subtract the chosen cue offset from the desired picture time to get the clip start. For a forward trim use (anchor − trim start) ÷ speed. For reverse use (trim end − anchor) ÷ speed. These are starting points. For a whip at 5.00 s, Whoosh at 1.5× starts at 4.35 s. Trim the tail to leave space for the next shot.



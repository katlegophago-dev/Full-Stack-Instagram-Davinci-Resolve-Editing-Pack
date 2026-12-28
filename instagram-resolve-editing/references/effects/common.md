# Community • Effect Toolbox

**27 tutorials | Resolve Free on Mac | Edition 2**

Use the [router](../effect-router.md) to pick a technique and read its linked numbered card. Each card gives the source file and approximate elapsed seconds, the visible effect, the steps to recreate it, a reason to choose it, a fallback, a quality check and a suggested sound.

### How to interpret the recipes

The evidence comes from the uploaded video frames, captions and visible settings. The steps turn those demonstrations into working instructions, filling in setup, safety and quality checks. Values described as shown are screen readings, sometimes partway through an adjustment. Suggested timings, substitutions, sound ideas, style ratings and examples are editorial choices. The eight supplied effects were auditioned separately from the tutorials. The cards have not been run in your Resolve installation.

**Three separate checks matter.** An effect can be visible in a tutorial, available manually in Resolve, and still unavailable to the installed bridge. The prior Mac test confirmed animated zooms on a duplicate. It skipped speed ramps and transition changes. The cards describe recipes, with no implied automation support. Check the [Blackmagic Resolve 21 Studio feature list](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf) before relying on Studio effects such as Depth Map, Film Grain or Analog Damage. Treat third-party packs as optional. Reject watermarked output.

### Common starting points

- **Musical timing.** One beat lasts 60 divided by BPM seconds. At 120 BPM and 30 fps that is 15 frames. An eighth note is 7.5 frames, so alternate 7 and 8 frames or use exact waveform markers. Cut to the actual performance where it drifts. Keep the music continuous under all picture changes.
- **Visible push-in.** For a Simplisto test on a clean medium or wide shot, keyframe linked Transform Zoom from 1.00 to 1.12–1.20 over roughly 8–16 frames at 30 fps. Ease the keys and preserve the focal point. Anchor the end to the accent. Check the actual rendered motion at phone size. Reduce magnification or skip if quality suffers. This is a proposed alternative to the barely visible 6% test.
- **Stabilisation.** On a duplicate, choose a shot with unwanted shake. In Inspector → Video → Stabilization start with Translation and Stabilize. Inspect the crop and edges. Try Similarity if rotation remains. Back off or skip if the horizon bends, walking becomes floaty or the intentional whip disappears. Check framing again after zooms. These are editorial defaults.
- **Still to live.** Choose a still and a moving frame sharing shape, angle and scale. Put the still above the matching frame and temporarily lower opacity to align two landmarks. Restore full opacity. End the still on the beat and let motion begin immediately below it. A hard cut often works. Add #06 for a shutter or #23 for a controlled background change.
- **Reading the tracks.** V1 is the main picture. V2 and V3 are higher picture layers. A3 means the third audio track. Adjust track numbers to fit the duplicate. An adjustment clip affects underlying pictures during its span. Isolate a move if it would affect a title or a second shot accidentally.


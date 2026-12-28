# Community colour grading v1

These are provisional starting points for review on real footage. the user’s approved reference and project settings take priority. Preserve their chosen song, existing mix, original grades and timelines.

## Single-pass workflow

1. While selecting shots, group by camera, recording mode and lighting. Reuse one representative still per setup plus outliers and the ends of shots with changing light. Compare the original and proxy at the same frame if they differ. Never infer Log or HDR from camera brand or a washed-out thumbnail.
2. Check source transfer, gamut, data levels, project management, existing transforms and output target. Verify tagged iPhone HLG/Dolby Vision, DJI D-Log M or standard Canon footage independently. Apply only the correct input handling for each mode. Never add a second technical LUT over a managed conversion or baked look. If unclear, retain the existing interpretation and flag the uncertain clips. Confirm the intended output before any project-wide change.
3. Pick a reference shot for each lighting setup. Check waveform and RGB parade when available. Correct exposure, white balance and contrast before matching saturation. Compare adjacent cuts on the same output transform. Keep actual changes in weather, location and time of day visible.
4. Judge skin against the same person's clean reference in similar light. Preserve depth, undertone and highlight detail across complexions. Avoid lifting darker skin to an arbitrary brightness, turning warm skin orange or neutralising deliberate venue lighting. Under hard sun inspect forehead highlights and white shirts. At dinner protect faces while retaining warm practical lights. At night check lifted shadows in motion for noise. Preserve Reef Blue paint by comparing it in similar light.
5. Apply the chosen look below after balancing. Use a neutral comparison and one styled option for the main reference. Adjust per shot before propagating. Do not reuse one camera's input correction for every source.

## Look by form

| Form | Creative intent | Back off when |
| --- | --- | --- |
| Simplisto | Clean whites, rich midtones, natural faces and controlled highlights. Let one accent colour stand out. | Black clothing loses texture, greens become fluorescent or car paint shifts towards teal. |
| Montage | Match the series for density and warmth while respecting finished photographs. Keep the white page and borders outside the image grade. | The canvas changes colour on a swap or adjacent portraits change skin tone. |
| Vintage Normal | Start from balanced colour. Try softer contrast, a slight warm bias and restrained digicam colour. | Blacks turn grey, skin looks yellow or the image looks fogged. |
| Vintage VHS | Build on Normal with slightly reduced chroma and a softer black floor. Keep tape texture and cadence separate from the grade. | Faces smear or night detail disappears. Reserve simulated green night vision for a requested insert. |
| Complexo | Define a palette per story section and protect a recurring subject colour through changes of location. | Contrast or split tones distract from the subject or cause a jump within a scene. |

## Execution and acceptance

Use the master bridge gate once. Work on a duplicate. Check supported readback and existing grades before writing. Verified ASC-CDL controls can shape global slope, offset, power and saturation. They cannot isolate a face or replace a proper HDR transform. If an operation is unavailable, report the shot and exact manual adjustment. Never reset grades, change servers or flatten media as a workaround.

Compare before and after at matching frames. Inspect cut boundaries, real-time playback and the requested export when available. Reject newly clipped channels, crushed detail, visible banding, amplified noise and colour flicker. Back off the suspect adjustment and check again. Report what was inspected visually, what was measured, and what remains unverified. Save the approved reference and decisions with the edit list.

## Read only the relevant reference






Use third-party examples as guidance. Keep the current Resolve Free workflow. No extra media processing, installations or cloud transfers without approval.

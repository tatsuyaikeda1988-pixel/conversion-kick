---
name: device-report-diagnosis
description: Use when a user reports a device-visible defect, reload, navigation reset, invisible or misidentified element, sound issue, or a fix that did not appear on device. Diagnose from the observed evidence and verify the rendered result before deliberating or rebuilding.
---

# Device Report Diagnosis

## Start from the observation

- Write down every trait the user reported before naming a cause. Cover how often it appears, when in the session it appears, which screen or mode it appears in, where it sits, how big it looks and what happens when the user interacts with it.

- Treat the screenshot and the reported frequency and outcome as primary evidence. A plausible mechanism in code does not outrank them.

- Treat a trait that contradicts a candidate as disqualifying that candidate. Do not explain the contradiction away with a second mechanism until the other candidates have been checked.

## Enumerate every candidate

- Search the code and assets for all elements that could match the reported appearance, not only the feature the report first brings to mind.

- Include markers, glints, highlights, guide lights and other helper elements in the candidate list. Include elements drawn without depth testing and elements whose body can be hidden by scenery, fog or clipping while a glow or label stays visible.

- Compare each candidate against every reported trait. Check how often and when it can appear against the reported frequency, its distance and size against the apparent size in the screenshot, and its interaction result against what the user got.

## Verify before deliberating or building

- Run a discriminating check when more than one candidate survives. Hide or disable one candidate, log when it appears, or compare screenshots across builds, and let that result settle the identity.

- State the identity as uncertain while it is uncertain. Name the surviving candidates and the check that will separate them instead of presenting the likeliest one as confirmed.

- Start design deliberation, feature removal and rebuilds only after the identity is verified. Deliberating presentation or necessity for the wrong element wastes the deliberation and can remove a feature the user never complained about.

## Trace reload and navigation resets

- Treat a loading screen, a return home or an old screen during browsing or play as a reload report until the log proves otherwise. Separate a document reload from a screen re-render and from a state restore, because each has a different cause and fix.

- Enumerate every path that can reload, replace or reset the document before naming one. Include explicit reload calls, stale document and freshness guards, service worker and cache updates, history restoration, memory pressure regeneration, save slot and reset actions, and timers or fetches that resolve after the user has started interacting.

- Check the guard timing against the report. A freshness check that starts before interaction and resolves after it can still reload mid-browsing, so record build identifier, from and to screens, whether the user had interacted, and which trigger fired.

- Ask for the in-app diagnostic log or its screenshot at the first recurrence, before a second claimed fix. Code reading and a source grep for reload calls do not rule out a guard, a cached old document or a platform regeneration.

- Soak test the exact reported path before reporting a fix. Visit every tab the user named, enter the named mode, interact first, then wait past every guard, fetch and timer interval, and repeat the visit. State plainly when the build environment cannot reproduce device memory pressure or a cached old document.

- Never present a reload fix as done from an audit pass alone. Name the build, say what the soak test covered, and say that the user checking the reported path on their device is what confirms it. Note honestly when an already delivered old document may still reload once before the new build takes over.

## Verify a build boots before delivering it

- Treat a syntax check and a source grep as no proof that the build runs. Boot the built page to its home screen, open every screen the change touched, and read the console before presenting the build as working.

- Audit large deletions in the diff before delivery. When a rewrite drops a block of code, search for remaining references to the names it defined and sweep for undefined functions, because a missing helper called during initialisation can leave the splash screen hanging with no visible error.

- Check that error logging and error display can never kill initialisation. Guard optional blocks so one failure degrades that feature instead of stopping boot, and make a loading screen either finish or show the error rather than hang at a save loading step.

- Check that saved state survives boot. Set a non default choice such as equipped gear, reload, and read it back, and load an old save to confirm new fields take defaults. Fail a boot path that overwrites a saved choice with a starting default.

- Say plainly which path stayed unverified when the audit browser times out or a probe cannot reach the changed screen, for example behind a locked mode. Do not report that path as verified, and ask the user to check that exact spot on their device.

## Verify the claimed feature on the rendered screen

- Treat logic existing in source as no proof that a feature exists for the player. For every claimed new or fixed object, drawing, effect or animation, render the actual screen at the target aspect ratio, capture it, and confirm the thing has visible pixels inside the viewport, is not occluded by a wall, scenery or interface layer, and is large enough to identify at play distance.

- Trigger the feature through the ordinary play path and watch it happen. A replay, popup or effect that source review says must fire still fails when a normal hit, miss or completion does not show it, and a second claimed fix for the same invisible thing requires rendered proof rather than a stronger source argument.

- Check every variant and instance, not one sample. Sweep all weapons, stages, episodes and enemy types that should draw or appear, because a missing drawing branch or a placement behind scenery usually affects only the newest or one specific instance while the sampled one looks fine.

- Verify animation across time, not in one frame. Sample frames through a full cycle and confirm the subject moves, arrives in the stated count and order such as one at a time rather than in a batch, restarts when it should loop, stays inside the frame, and keeps the camera focus on the subject rather than the surrounding room.

- End the action midway and leave the screen. Confirm looping sound, drawn effects and input state stop at game end and on exit, and do not carry into the next screen or session.

- Report the rendered evidence with the build, naming the screen, variant and moment captured. When a path cannot be rendered or triggered in the build environment, name that exact path as unverified instead of reporting the feature as implemented.

## Verify claimed sound can be heard

- Treat a running scheduler, a timer flag or notes scheduled in code as no proof that music or sound is audible. Report the peak and sustained gain of each part, how fast it decays, and the level in decibels beside a reference sound the player already hears, such as interface taps, shots and enemy telegraphs. A melody ten to twenty five decibels under those references, decaying to near silence within a beat, is not playing in any sense the player can confirm.

- Check the parts against the target speaker. A low bass line that a phone speaker barely reproduces cannot carry the claim that music plays, and a gain cap chosen to protect combat telegraphs must not be applied unchanged to quiet menu screens. Separate menu and combat levels, and state both numbers in the delivery report.

- Walk the path the player uses to check the sound. When the setting screen itself is silent by design, selecting the option there must play a short preview in the actual arrangement or say plainly where it will be heard, because the screen where the player goes to verify is the one place the feature must not be a black box.

- Check the audio unlock and recovery path before delivery. State what starts the audio context, usually the first tap, so opening the page and waiting is not reported as music playing. Resume must complete before scheduling, an interrupted context must resync, and one failed start must retry on the next tap instead of latching silence for the whole session. Put mode, desired state, timer and context state in the diagnostics line so a report of silence can be read from one screenshot.

- Say plainly when audibility itself is unverified. Gain numbers and a running timer in the build environment do not confirm that the user hears it at a sensible level against telegraphs on their device, and the delivery report names that check instead of claiming the music plays.

## Fix and report

- Treat a report that the thing is still present after a claimed fix as evidence that the identification or the fix was wrong. Re-enumerate the candidates and fix first, and explain origins after.

- Report the build identifier with every fix. Separate what was verified in the build environment from what still needs the user to confirm on their device, and ask them to check the exact spot they reported.

- Say plainly when an earlier decision rested on a misidentification. Leave whether that decision stands to the user, and do not revert it unilaterally.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for a screenshot or the in-app diagnostic log early when the report alone cannot separate candidates. One image with position and size usually narrows the list faster than another round of code reading.

- Add a temporary occurrence log or diagnostic line when the phenomenon is intermittent. Remove it once the identity is settled, or keep it behind the existing diagnostics display.

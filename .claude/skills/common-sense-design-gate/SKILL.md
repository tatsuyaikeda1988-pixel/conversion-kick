---
name: common-sense-design-gate
description: Use before presenting or building a game or app design proposal, council result, or build delivery. Applies pass/fail common-sense tests for reward, choice, legibility, fairness, causality, wording, specified form, and acquisition invariants.
---

# Common Sense Design Gate

## Run the gate before presenting or building

- Apply this gate to every game or app design proposal, council result and build delivery that changes progression, rewards, equipment, navigation, scene, physics, effect sequence, specified form, player facing wording, weapon class promise, sound identity, duplicate entries, acquisition routes, state combinations that gate a feature or what a screen shows first.

- Apply it to inherited screens the work touches as well as new designs. A design that predates the current review can still fail the user in the same way.

- Mark each test below pass or fail with the numbers or screen facts behind the mark. A balanced average score does not override a failed test.

- Send a failed design back for revision before presenting it as ready. Say plainly which test the deliberation or build missed instead of dressing the result up.

- Put the gate tests in every delegation brief for a proposal or build and require the numbers back. A report with no gate lines means the gate did not run, however strong the deliberation score looks.

## Test reward, progression and choice

- Compare the harder option with the easier one it competes against. Put difficulty, target size or failure risk beside reward and expected return, and fail the design when the harder choice does not pay more.

- Check every progression requirement for skill expression. Fail a requirement whose main route is only a cumulative count of plays, hits or kills, and make a technical task that one good session can clear the main route with the count kept only as insurance against getting stuck.

- Protect existing progress when a requirement changes. Unlocked content and in-progress counts never move backward.

- Try to stack everything at once. Fail the design when all equipment, upgrades or bonuses can stay on together with no cap, slot limit or trade-off, because then there is no choice left to make.

- Check for a dominant build or route that makes the alternatives decoration. Price it, cap it or give the alternatives a scene where they win.

- Check every acquisition route against the collection invariant it sits beside, not only its price. Fail a deterministic named purchase that grants the finished item when collection is meant to run through draws, fragments or cards, even when expected draw cost is lower: certainty, bypassing the play-rate limit on draw tickets, deleting the reveal, and leaving partial progress as a double charge each kill the draw on their own. Selling one fragment or card at a time with a shelf stock limit and restock tied to a completed play keeps the invariant, and four taps to the finished item at an ordinary price does not. Self-diagnostics must assert the invariant itself (for example, buying a card never sets the item unlocked), not only compare prices.

- Price a deterministic fragment or card route by expected value, never by nominal total alone. Four cards at one quarter of the old finished price is not the same price as the old item, because the draw route rarely costs its nominal ceiling. Table both routes from each partial state, such as zero to three cards already owned, with deterministic total, expected draws, net spend after duplicate refunds or conversions, plays needed to earn the draw tickets, and the stock and restock limit in plays. Fail the shelf route when it beats the draw on net cost and plays while also removing uncertainty, unless it is deliberately priced and labelled as a certainty ceiling at a clear premium over expected draw cost. Show the remaining count and the total to complete on the shelf itself, so the player never has to multiply a per card price in their head.

## Test the first glance and the first action

- Name the primary action and the primary information on each changed screen. Fail the screen when either sits below secondary content that the user must scroll past, and record the scroll distance or tap count that proves it.

- Show primary comparison information by default. Fail a design that hides it behind an icon whose meaning a first-time user cannot guess.

- Read every new label, icon and state indicator as a first-time user. Fail it when the name does not say what the thing is, when a conversion such as three fragments making one material is not shown pictorially, or when the inactive state blends into the background so progress cannot be read.

- Fix legibility with naming, shape, contrast and placement before adding explanatory text. Text that explains what the screen should show is a sign the screen failed.

- Walk the tutorial path after any navigation change. Every step must point at something visible by default in the new layout.

## Test visibility, fairness and causal meaning

- Fail any threat that can damage the player from off screen or before its telegraph is visible. Record where the attacker and its projectile are on screen at the moment damage lands, and check that the projectile visual path matches the hit and damage timing.

- Fail a character, companion or reward the player must choose, collect or care for when it has no visible form at the choice point and when its effect occurs. A name in a list is not a presence, and a marker left behind by a missing model is a failed render, not a design.

- Count appearances before approving a rare or special element, separately for each source that can produce it, such as the player's own companion, a wild rescue spawn and a scripted event. Fail it when any one source shows so often per stage or per minute that rarity and gratitude are gone, and prefer appearance tied to the effect moment over permanent residence when residence only obstructs. Capping one source while another floods the screen is a failed count.

- Check that activation matches the fantasy. Fail a companion or helper that only works from a button press when its role calls for automatic action on a condition or timer, and state the trigger and interval in numbers.

- Trace every care, shop and consumable action to a visible consequence. Fail feed, train, rest or buy actions when the player cannot see what changes, what happens if they skip it, or when stock runs out and what restocks it. Unlimited repurchase of a special item fails this test.

- Check that an attachment or upgrade changes use, not only appearance. A sight must move the aim anchor and sight picture to its centre, and fail any equipment whose effect cannot be felt or seen in the moment it is meant to help.

- Inventory enemy and faction sound by source, not by label. List voice, telegraph, hit, death and eating or operating sounds for every kind with the sample or motif behind each, and fail kinds or factions that share the same sample at the same or pitch shifted rate, a fallback that crosses into another faction voice, or a material sound that contradicts the body, such as flesh and chewing on a machine. Pitch alone is not identity. Telegraph sounds must outrank ambient voices when a simultaneous voice cap applies, and self diagnostics must assert that no route from the new faction reaches the old faction samples.

- Place each setting where the player would look for it and name the mode in every unlock condition. Fail a companion setting filed under records, and fail a condition that does not say which mode counts and whether the current run counts toward it.

- Fail a new system that ships fully unlocked or clearable with starting equipment when progression is its point. Stage the unlocks, give exclusive routes such as gacha only or hidden conditions where collection matters, and check the starting loadout against the first clear.

## Test wording, exact instructions and state integrity

- Read every compressed summary line cold, as a player who has not seen the detail. Fail a line that crams mode, condition and remaining count into shorthand that does not parse on its own, and make the entry an invitation that names the reward and leads to detail on tap instead of a squeezed explanation.

- Delete a label that does not parse or that duplicates an adjacent button, rather than explaining it. Check every symbol against the other meanings on the same screen, and fail a mark that reads as score or rating when it means stage count or difficulty. Use the plain word when a symbol collides.

- Treat an exact number, rate or wording the user stated as the design value, not as an input to average. Deliberation checks side effects at that value, and any different value is named plainly as a deviation from the user instruction with its reason, never presented as the same instruction softened.

- Trace every event, rescue or timed objective to both endings. Fail an event that succeeds on its own while the player ignores it, and require the player action to change the outcome and inaction to be able to fail it.

- Fail a duplicate entry that adds no choice: when pressing a button and doing nothing lead to the same next state, the button is decoration and every other choice on that screen pays a deadline and a defensive tap. This covers auto-restart timers on result screens, where reading, sharing or going home must not race a countdown, and where the tap meant to stop the timer must not also trigger the button under it. Saving one tap is not worth the player's choice of when to continue.

- Check terminal states at the moment they trigger. Fail a death or game over state that still accepts input or keeps recording kills, score or progress after it begins, and lock input and freeze the record in the same moment.

- Test a dominant weapon or route by its interaction numbers, not only its damage. Compare fire interval against enemy flinch or stun duration, sustained output against alternatives, spread and falloff under continuous use, and name the scene where it loses and the cost of using it carelessly. Fail a weapon with no losing scene.

- Check a weapon against the class promise its name and price make. Table per shot power, fire interval, sustained output and body shots to kill against early and late scaled enemy health for each class beside the class below it, and fail a higher class whose sustained output and shots to kill both lose to the lower class, or whose one shot promise silently breaks when enemy health scales. Show the actual power number where the player chooses, in the shop comparison and in trial damage numbers, and name any deliberate exception in its description, such as a low power rapid fire model, so a correct exception does not read as every model in the class dealing the same damage.

- Present only choices the user actually faces, in plain words that name what will happen. Fail an option built on an internal priority label, a process stage or a partial scope the user never asked to choose between.

- Treat the exact form the user specifies as the design, not only its numbers and outcome. Restate layout, simultaneity, order, loop and interaction as a checklist, such as three items side by side stopping in sequence before one combined reveal, and fail a functionally equivalent substitute such as picking one at a time. Deliberation may flag side effects of that form, but replacing it needs the deviation named and approved first.

- Inventory every player facing line the work adds or changes, plus the inherited lines on the screens it touches, and read each one cold in the plain language the player uses. Fail a line that exposes system or physics settings as settings, coins a compressed metaphor, drops the subject or object, or names an abstract quality without saying what changes. Rewrite it as who or what changes, by how much and when, or delete it.

- Prefer the literal line over the flavour line. A subject, a change and a number that parses at first read passes, and a stylish phrase that needs the system vocabulary behind it to parse fails however short it is.

- When the user flags wording in general or asks for a whole surface to be rechecked, audit every line on that surface and report how many were checked and changed. Fixing only the one quoted line leaves the same fault in the lines beside it.

## Test situational coherence and usable physics

- State the scene in one plain sentence before scoring it. Name where it happens, who is there and why each target or object is in that place, and fail a scene whose placement could not happen in that world.

- Keep mystery inside a normal world. One unexplained element can stay unexplained, but fail a design that calls an incoherent placement surreal or mysterious when the surrounding place, people and objects do not first read as ordinary life.

- Check a reference the user names before designing from memory of it. Verify its skeleton of place, mission structure, choices, duration and core skill, borrow that skeleton rather than its surface, and say plainly when the current design needs its skeleton replaced instead of its numbers tuned.

- Make claimed physics change the outcome. When distance, gravity, drag or wind are part of the design, judge a moving target at impact time so lead is required, give a ruler that reproduces the correction such as mil dots and a stated zero, and fail flight time that is only presentation.

- Keep one honest scale for physics exaggeration. Check that nominal distance matches placed distance and that gravity, wind and speed are not each exaggerated by a different hidden factor.

- Align sight centre, ballistic centre and hit display as one check. Measure the offset between the sight picture, the judged centre and the hit marker across weapons and distances against a stated tolerance, and fail a correct ballistic centre whose marker or reticle teaches the player a different aim point.

- Never substitute equipment or a loadout silently. When a mode needs a specific item the player has not equipped, warn before the start naming the actual items involved, and make the start button itself state any swap it will perform.

## Test sequence, wording against implementation and hint level

- Restate the order the user stated before deliberating an effect, and treat that order as the design. Fail a proposal that moves the effect before the judgement when the user asked for judgement first and replay after, however good the information argument for the other order sounds.

- Check the felt order, not only the logic order. Score, record and result timing are part of the sequence, so holding the score popup until after a replay can reverse the order the player feels even when the code judged first. Fail any unexplained cut inserted between the action and its judgement.

- Trace an effect as one causal chain from origin to endpoint. The projectile leaves the muzzle rather than spawning at the camera, the drawn path follows the actual trajectory as it travels, the endpoint lands at the actual hit place with a body or object reaction that matches the material, and the stop point is stated. Fail a faithful middle with a false start or a silent end, a ghost or sparks where a person was hit, and decoration that moves the trajectory centre line it claims to reproduce.

- Check that the feature actually appears in the ordinary case the user will play first. Count how rating gates, skip learning and weapon or mode restrictions combine, and fail a feature that grading, learned skipping or a class restriction can silently suppress, or that only exists for one equipment class when the mode allows others.

- Audit every wording promise against the implementation line by line. For each condition, label and briefing line, name the code fact behind it, covering weather, light, obstruction, reward multiplier and whether the selection persists. Resolve each mismatch on the wording side or the code side before shipping, and fail a known mismatch left in place or an easier option that quietly pays more than the harder one it competes with.

- Test every combination of states that gates a feature, not each condition alone. Enumerate setting on and off, season or date window, mode and screen, and unlocked or locked, then assert the feature state for each combination in self diagnostics. Fail a caller that short circuits on one condition, such as playing music in a side stage while the setting says never or the season is outside the window, even when the pure decision function passes its own unit checks. The wording on the setting must name where the feature happens when it only happens in named places, and any preview that breaks that scope is named as a preview.

- Match disclosure to the in-world voice. Where the fiction is a letter, a request or hearsay, give hints rather than full settings, keep distance numbers, system names and record rows out of the in-world card, and check truncated stamps still tell the options apart. Still hint the reward difference, so the reason to choose the harder option is visible without a spec sheet.

## Report the gate result

- Present the pass and fail lines with their numbers beside the proposal or build report. Keep the failed test visible even when the rest of the design is strong.

- Separate what was checked on a rendered screen or in simulation from what still needs the user to confirm on their device. A passing gate is not a device confirmation.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render the first viewport at phone size and read it cold before scoring. Scroll distance, hidden defaults and invisible inactive states show up faster in the render than in source reading.

- Simulate expected return for competing options when reward and difficulty pull in opposite directions. One set of numbers settles arguments that opinion scoring leaves open.

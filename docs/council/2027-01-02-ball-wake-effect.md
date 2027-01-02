# Ball wake effect (2027-01-02)

Kei: contact effect is too small / camera follows the ball so it cannot be seen;
suggested emitting from the ball until first bounce.

Council (28 regulars + 2 guests): conditional adoption. Literal emission until
first bounce is too long (first bounce 1.9-3.1s, goal-plane judgement often
0.55-1.97s); whole-flight emission becomes an aura implying success.

Recommended spec implemented:
- Center (|x|<=10): cap 1.20s, rate taper 90->35/s, life 0.42-0.48s,
  white-gold/amber sparks with dark rim; green always emits, intensity scales.
- Near center (10<|x|<=22, q>=0.80): cap 0.85s, 55->30/s, paler gold.
- Stable: cap 0.55s, ~28/s, faint blue-white round particles.
- Miss (|x|>22 or near with q<0.80) / legacy: no wake, contact dust only.
- Golf rate x0.8, charge x0.7, caps unchanged. CPU same rules, sim time.
- Stop at earliest of cap, first landing/bounce, goal/ring-plane crossing,
  defender block/catch, post/bar/ring/obstacle contact, water/sea/lava/OB.
  No emission during roll. Fade <=0.45s, block/catch/hazard <=0.18s.
- Spawn rear-lower hemisphere, inherit 0.5x ball velocity, screen-clamped
  6-13px, normal blending, dark rim, depthTest on. Trajectory trail dimmed
  while emitting. Pool 96, alive cap 64, one draw call.
- Reduced motion: rate halved, cap 0.60s, size x0.85, alpha x0.65.
- Sound unchanged: event-only, no loop while wake emits.

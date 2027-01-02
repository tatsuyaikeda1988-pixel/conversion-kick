# Council Report: Kick contact effect 2027-01-02

- Date: 2027-01-02
- Request: キックにエフェクトを入れて。バーの緑内に入ったら、キックの瞬間火花が散るようなエフェクトはどう？
- Council: 28 regulars + 2 guests (first-time player, rugby kicker). Proposal as-is ~69/100, recommended spec 86-88/100, conditional adoption.
- Recommended spec implemented:
  - Effect fires at actual kick contact only (not at bar lock, not when the needle passes center).
  - Full tier (|x| <= 10 and q_eff >= 0.92): white-gold flash + 18-24 grass/dirt particles backward/downward, 280-380ms.
  - Semi tier (|x| <= 22): 8-12 particles, 180-240ms, no flash.
  - Outside / stable / no-bar: baseline dust 4-6 particles, no flash.
  - Perfect step-in (plant offset within 0.08s, same window as the +1 bonus): separate ring at the plant foot.
  - No text, no green particles, no trail/star/confetti/screen shake/hitstop. Effect shows contact quality only, ends before the result, does not cover ball/arrow/defenders.
  - Sound: existing event-only kick sound only; center contact gets a brighter attack transient at about +2dB. No chime/cheer/loop.
  - CPU/versus use the same rules from actual x/q_eff; golf counts scaled by 0.7. Reduced motion: no flash, particles reduced to 1/3 (sound distinction kept). Particle pool capped at 48.
- Replaces the previous every-kick 70 green forward particles (splash burst unchanged).

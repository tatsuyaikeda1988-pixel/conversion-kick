# Council Report: Event-only sound, try slot animation fix

- Date: 2027-01-02
- Request: Kei — constant hissing sound (「常に流れている状態になってる。
  サーって音。音は発生時だけにして」); try slot animation not playing
  at all on device (「トライスロットのアニメーションゼロなんだけど」).
  Pure bug fixes, no design change.
- Implemented: removed always-on ambient noise loops (rain/crowd gain
  nodes driven every frame) so sound plays only at event occurrence;
  try slot runner/shout animation moved from CSS keyframes gated by
  prefers-reduced-motion to JS Web Animations started after a double
  requestAnimationFrame, reveal timings extended (first candidate
  0.72s, second 1.18s, selectable 1.80s), tap-to-skip guard for the
  opening tap, animations cancelled on close/stop.
- Verification: diff against previous Space build (ee951c0) limited to
  audio ambient removal and slot animation code; Space file stable
  (1,464,015 bytes, SHA-256 78a548ae…). Device confirmation pending.

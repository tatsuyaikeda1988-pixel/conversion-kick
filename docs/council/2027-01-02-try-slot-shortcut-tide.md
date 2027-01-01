# Council Report: Try slot, shortcut roll, island tide, practice kick method

- Date: 2027-01-02
- Request: Kei — slot with a player scoring a try and two items appearing
  (no written sound effect; "TRRRRRYYYYY"), shortcuts that actually roll
  like shortcuts on every course, island H4 half suddenly becoming water,
  and practice after a miss suddenly switching kick method.
- Report: research_notes/conversion-kick-shortcut-try-2027-01-02.md
  (conditional adopt, recommended spec approved by Kei).
- Implemented: try演出 (run, ground at 0.35s reveals first candidate icon
  for everyone, placing the ball at 0.75s reveals second candidate plus
  names/specs, selectable at 1.35s, tap to skip, reduced-motion instant,
  candidates fixed before the演出, others' picks hidden until all decide);
  branch-band terrain/slope/width/exit fixes so the shortcut rolls at
  least as well as the detour (par and global roll constants unchanged);
  island H4 curved shoreline shared by rendering and judgement, gentler
  tide levels, ping-pong tide with animated shoreline and HUD direction;
  practice keeps the current kick method (continuous-kick miss enters
  practice as そのまま, no bar/step-in unless explicitly toggled).
- Verification: branch centerline sampling on all 15 branches (no hazard
  on shortcut/detour centerlines), tide edge vs judgement mismatch 0 at
  all levels with the centerline dry at high tide, audit pass, probe
  drove slot reveal and continuous-miss -> practice (そのまま).
- Deviation: gelande H6 band extended forward only (extending backward
  would wall off the ice slope); drop point moved off the detour line.

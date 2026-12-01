"""Shared 2D geometry for the Eiki SSL-0 elevator foot (322-20401), FLOOR-VIEW frame.
X runs along the bar from E (rubber-foot screw at the end AWAY from the guide bar)
toward E' (rubber-foot screw at the guide-bar end). +Y is the side the stud and guide
bar sit toward when you look at the FLOOR side. Units: mm."""

V4 = dict(
    EE=176.0,                 # E to E' foot-screw spacing. Manual: 172. Photos: 172-180. Not fit-critical.
    S=(82.6, 13.5),           # elevator stud centre   (photos agree within ~1.5 mm)
    G=(115.4, 5.0),           # guide bar centre       (photos agree within ~1.5 mm)
    H=[(71.7, -12.7), (101.2, -11.2)],   # the two through holes (bracket-screw head clearance)
    BOSS_R=10.5,
    # outer envelope, from the bracket-face photo (IMG_2522) + floor photo (IMG_2461)
    TOP=[(0, 9.5), (15, 13.5), (35, 17.5), (59, 21.8), (78, 23.2), (100, 24.1), (118, 24.6),
         (128, 22.0), (153, 14.0), (165, 11.0), (176, 9.5)],
    BOT=[(176, -9.5), (162, -10.0), (140, -15.5), (124, -20.6), (112, -22.0), (66, -22.0),
         (48.5, -19.3), (29, -15.8), (9, -11.8), (0, -9.5)],
)

V3 = dict(   # v3 as shipped (floor frame, before its export mirror)
    EE=172.0, S=(86.0, 11.5), G=(119.0, 12.5),
    H=[(76.5, -12), (91.5, -11.6), (103.5, -11.6)], BOSS_R=11.0,
    TOP=[(0, 9), (30, 10), (55, 17), (75, 22.5), (118, 22.5), (132, 19), (148, 12), (158, 9), (172, 9)],
    BOT=[(172, -9), (158, -9.5), (146, -14), (132, -21), (118, -23.5), (85, -23.5), (60, -17), (35, -10), (0, -9)],
)

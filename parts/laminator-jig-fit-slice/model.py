"""Laminator jig Fit slice: 20 mm of the jig's front arm through one screw hole.

Built from `laminator-corner-jig`'s own Params, so whatever is fixed here carries into the
jig. Printed with one `laminator-jig-jaw` and tried on the real feed table edge before the
whole jig is printed. Prints lying flat, the face that rests on the feed table down; the
screw hole sits at x = 0.
"""

from dataclasses import dataclass

from build123d import Part, Pos

from printlab.parts import load_part

jig = load_part("laminator-corner-jig")


@dataclass(frozen=True)
class Params:
    length: float = 20.0  # mm along the arm; spec #36


JIG_PARAMS = jig.Params()


def build(p: Params = Params(), jig_params=JIG_PARAMS) -> Part:
    return Pos(-jig_params.screw_x[0], 0, 0) * jig.front_arm_section(jig_params, p.length)

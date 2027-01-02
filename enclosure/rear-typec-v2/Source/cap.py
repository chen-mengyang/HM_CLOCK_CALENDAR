"""HM42 original button cap reconstructed in the source STL frame, dimensions in mm."""
import FreeCAD as App
import Part


CAP_CENTER = (115.641176, 21.897892)


def build_cap(width=5.6, flange=1.0, height=4.0, diameter=3.3,
              edge_radius=0.5, tip_radius=0.5, stem_offset_y=0.037277):
    """Return one analytic solid. The moulded stem is slightly off-centre on the flange."""
    base = Part.makeBox(width, width, flange)
    # Round the four uprights and the four upper edges together to form spherical corners.
    base = base.makeFillet(edge_radius, [
        e for e in base.Edges if e.BoundBox.ZMax > flange - 1e-6
    ])
    origin = App.Vector(width / 2, width / 2 + stem_offset_y, flange)
    stem = Part.makeCylinder(diameter / 2, height - flange, origin)
    stem = stem.makeFillet(tip_radius, [
        e for e in stem.Edges if e.BoundBox.ZMin > height - 1e-6
    ])
    part = base.fuse(stem)
    if len(part.Solids) != 1 or not part.isValid():
        raise ValueError("Cap parameters do not form one valid solid")
    cap = part.Solids[0]
    cap.translate(App.Vector(CAP_CENTER[0] - width / 2, CAP_CENTER[1] - width / 2, 0))
    return cap

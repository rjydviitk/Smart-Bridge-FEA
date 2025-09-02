import cadquery as cq

length = 100.0  # mm
width = 30.0    # mm
height = 20.0   # mm

deck = cq.Workplane("XY").box(length, width, 5)
support1 = (cq.Workplane("XY")
    .polyline([(0, -width / 2), (length / 2, height), (length, -width / 2)])
    .close()
    .extrude(2))
support2 = support1.translate((0, width, 0))
bridge_model = deck.union(support1).union(support2)
cq.exporters.export(bridge_model, "bridge_model.step")
print("✅ Bridge model saved as bridge_model.step")

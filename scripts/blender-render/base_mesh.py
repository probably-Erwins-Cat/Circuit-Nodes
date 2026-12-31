"""Run with FreeCAD's Python to tessellate the repository STEP."""

import sys

import FreeCAD  # noqa: F401
import MeshPart
import Part

shape = Part.read(sys.argv[1])
mesh = MeshPart.meshFromShape(
    Shape=shape, LinearDeflection=0.015, AngularDeflection=0.12, Relative=False
)
mesh.write(sys.argv[2])

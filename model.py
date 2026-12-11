from pathlib import Path

from build123d import *

# measured widths
wheel_width = 19.42
axel_channel_width = 21.4

# measured diameters
wheel_diameter = 38.7
axel_channel_wall_diameter = 14.25
axel_channel_diameter = 8.7

# subtracted radius, the whole point of this, trying to make a smaller wheel to reduce height of treadmill
# I used 5mm. I don't know how far you can push it before the wheel doesn't reach the ground. 5mm worked for my purposes.
height_reduction = 0

# radii
wheel_radius = wheel_diameter / 2 - height_reduction
axel_channel_wall_radius = axel_channel_wall_diameter / 2
axel_channel_radius = axel_channel_diameter / 2

# shapes
WHEEL_BODY = Cylinder(wheel_radius, wheel_width)
AXEL_CHANNEL_WALL = Cylinder(axel_channel_wall_radius, axel_channel_width)
AXEL_CHANNEL = Cylinder(axel_channel_radius, axel_channel_width)

# output
model = WHEEL_BODY + AXEL_CHANNEL_WALL - AXEL_CHANNEL

# output boilerplate
output_dir = Path(__file__).resolve().parent / "outputs"
output_dir.mkdir(parents=True, exist_ok=True)

export_stl(model, str(output_dir / "wheel.stl"))

# Sketch-to-render video of an existing 3D model

Source: dannystuart/sketch-to-3d skill (https://github.com/dannystuart/sketch-to-3d). Check its README
for install and inputs; this file only covers when to use it.

What it does: takes a 3D model the user already has and produces a video that starts as a hand-drawn
sketch look and resolves into the rendered model. It is a presentation effect.

What it does not do: it does not create a 3D model from a sketch or a photo, despite the name. If the
user wants a model from a drawing, say so and point to a 3D generation tool instead; then this skill can
animate the result.

Verify: watch the output (or pull frames with ffmpeg) and confirm the final frames show the user's
model, at the expected orientation, with no missing parts.

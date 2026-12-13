# ManimGX for maths, algorithm and part animations

Source: https://github.com/academa-labs/manimgx. Rust/wgpu renderer with a Manim Community-compatible
API. MP4 output (1080p60 in the README example). Not ManimGL (3b1b's fork, different API).

## Why this

Manim Community's API is the one most examples and models know, but its Cairo/OpenGL rendering is slow
and fiddly to install (LaTeX, ffmpeg, cairo). ManimGX keeps the API, renders on the GPU via wgpu, and
bundles fonts, typesetting and video encoding in the wheel. 2D and 3D in the same scene: surfaces,
meshes, moving cameras.

## Install

```bash
python3 --version          # needs 3.13 or newer
pip install manimgx        # macOS, Linux, Windows
```

If Python is older, create a 3.13 venv (`uv venv --python 3.13`) rather than downgrading the package.

## Minimal 3D scene

```python
# scene.py
import manimgx as m

class Hello3D(m.ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * m.DEGREES, theta=30 * m.DEGREES)
        cube = m.Cube()
        self.play(m.Create(cube))
        self.begin_ambient_camera_rotation(rate=0.3)
        self.wait(3)
```

```bash
manimgx render scene.py     # writes Hello3D.mp4 (named after the scene class)
```

The README shows only `manimgx render scene.py`; for quality, output path or scene selection flags run
`manimgx render --help` instead of guessing Manim Community flags like `-pql`. Names follow Manim
Community (`Scene`, `ThreeDScene`, `Axes`, `Surface`, `Create`, `Transform`, `MathTex`...). If a class
is missing, check the README's compatibility notes.

## Algorithm animations

Model the data as mobjects (e.g. a `VGroup` of `Square`s with `Text` labels for an array), and animate
each algorithm step with `animate.shift`, `Swap`-style `Transform`s and colour changes. Keep the
algorithm logic in plain Python that yields steps, and the drawing in `construct`, so you can unit-test
the steps.

## Verify

1. The render exits 0 and the MP4 exists with non-zero size.
2. Pull a frame and look at it: `ffmpeg -ss 2 -i Hello3D.mp4 -frames:v 1 frame.png` (or open the MP4).
   A blank or black frame means the camera or objects are off-screen.
3. Duration roughly matches the sum of `play`/`wait` times (`ffprobe -show_entries format=duration`).

## Fallback

If ManimGX will not install (no wgpu-capable GPU driver, Python < 3.13 and no way to get it): the same
scene file usually runs on Manim Community after changing the import (`from manim import *` or
`import manim as m`) and rendering with `manim -qm scene.py Hello3D`. Say you fell back.

Licence: ManimGX code is MIT; the native wheels bundle x264 and are GPL-3.0-or-later as a whole;
FFmpeg parts are LGPL-2.1-or-later. Fine for making videos; mention it if the user wants to redistribute
the library inside a closed product.

# u3ih.github.io

Portfolio of Tran Trung Hieu. One static page: the profile photo rebuilt as a 2.5D scene in Three.js, which the camera moves through as you scroll.

- `index.html`: the whole site (HTML, CSS, JS, shaders).
- `assets/bg.webp`: the photo with the person removed and the gap filled.
- `assets/me.webp`: the person cut out, with alpha.
- `assets/relief.png`: R = background depth, G = body volume, B = person mask.
- `assets/photo.jpg`: the original photo, used when WebGL is unavailable and for link previews.
- `tools/`: scripts that made the assets, run locally (Depth Anything V2 small, ONNX).

Rebuild the assets from a new photo:

```bash
uv venv .venv && uv pip install --python .venv/bin/python onnxruntime numpy pillow huggingface_hub opencv-python-headless
MODEL=$(.venv/bin/python -c "from huggingface_hub import hf_hub_download as d;print(d('onnx-community/depth-anything-v2-small','onnx/model.onnx'))")
.venv/bin/python tools/depth.py "$MODEL" photo.png depth.png /tmp/photo800.jpg
.venv/bin/python tools/layers.py photo.png depth.png assets   # then convert me.png and bg.jpg to webp
```

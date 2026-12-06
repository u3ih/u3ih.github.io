# u3ih.github.io

Portfolio of Tran Trung Hieu: a static page with a Three.js career chain.

- `index.html`: the whole site (HTML, CSS, JS).
- `models/*.forma`: block and chain-link models written in [Forma](https://github.com/wrong-nebula/forma).
- `models/*.gltf.json`: those models exported from Forma as glTF with the buffer embedded.

Rebuild a model:

```bash
npx -y forma-3d eval --strict --out block.glb models/block.forma
```

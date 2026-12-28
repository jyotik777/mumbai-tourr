# Kaalman
A scroll-driven film set above Mumbai. Plain HTML, CSS and JS, no build step.

- `index.html`, `style.css`, `film.js`: the film. One WebGL shader moves the camera through layered 3D renders and adds mist, rain, reflections and the moving coat
- `assets/l`, `assets/s`: the layers for laptops and phones
- `run.js`, `assets/run`: the live 3D rooftop run. Jointed body, cloth coat, follow camera
- `assets/p`: landmark photographs
- `source/shots.py`: puts the photographs behind the rooftop
- `source/moves/`: cuts the motion capture into one performance
- `source/scene.py`: the Blender scene that makes the layers (`pip install bpy`)
- `old/`: the first version, the 3D ride from CSMT to Marine Drive, unchanged

The city is photographed in Mumbai by Jyoti Kamble. Motion: the data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217. 3D engine: three.js (MIT). Fonts: Antonio and Mukta (SIL Open Font License).

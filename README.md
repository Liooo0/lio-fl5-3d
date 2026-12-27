# Honda Civic Type R FL5 · 3D Cutaway & Custom Itasha Showcase

An interactive 3D cutaway & custom itasha livery showcase of the **Honda Civic Type R (FL5)** built with **Three.js** — featuring a **4K Cycles UV-baked Taihou (*Azur Lane*) full-body wrap**, interactive 6-view studio render gallery, X-Ray cutaway anatomy, explode view, paint/wheel switcher, and 100% offline-first vendored runtime.

**Live Demo**: **https://liooo0.github.io/lio-fl5-3d/**

![Taihou FL5 3D Exterior](shots/shot-exterior-release.png)
![Taihou FL5 3D Six Views](shots/taihou-3d-6view.jpg)
![Engine Bay](shots/shot-engine-release.png)
![Chassis](shots/shot-chassis-release.png)
![Cabin](shots/shot-cabin-release.png)

## Features

- **4K UV-Baked Taihou Itasha Wrap (Default Showcase)**: Full-body asymmetric custom livery re-baked as a `4096×4096` 12-tile WebP atlas (`livery/taihou_fl5_4k.webp`, 1.0 MB) in Blender 4.2 Cycles OptiX onto the **clean OEM PN-smoothed FL5 body**, and mapped at runtime (`aLivUv` custom attribute across ~530k polygons) with a spotless outer-envelope `2048×2048` raytraced AO atlas (`livery/taihou_fl5_ao.webp`) and a re-baked Cycles ground contact shadow (`livery/fl5_floor_ao.webp`):
  - **Driver Left**: Campus Taihou + cat + front fender chibi + `TAIHOU` quarter graphic + wing endplate & mirror wing emblems
  - **Passenger Right**: Bunny Taihou + cherry blossom watermark + front fender chibi + wing endplate & mirror wing emblems
  - **Hood & Roof**: Taihou μ fan + gold staves + `TAIHOU RACING` aligned around the carbon hood vent + roof red/black/white/gold V-chevron aligned around the shark-fin antenna
  - **Rear & Ducktail**: White/black/champagne-gold (`#C6A36A`) bumper with 5-petal golden sakura + 9-chibi Taihou ducktail strip (`2+2+1+2+2`)
- **Quick Camera Angles & Studio Render Lightbox**: One-click `3/4`, `左侧`, `右侧`, `俯视`, `车尾` camera presets plus an interactive 6-view finalized studio render modal (`🖼 痛车定稿六视角`)
- **Forzavista Showroom Look**: warm showroom key light bands + opposing cool skylight fill + a 360° horizon highlight ribbon wrapping the car in the PMREM environment; wet-look clearcoat paint (`clearcoat: 1.0`, `ior: 1.54`, `clearcoatRoughness: 0.028`); crystal-clear tinted glass showing the Recaro-red seats (the GLB's untextured seat zones coloured red + a warm cabin beauty light); semi-reflective polished showroom floor over Cycles-baked contact shadow; forged wheels + cross-drilled brake discs; glowing white LED DRL & ruby-red LED taillights (world-space + texture-luminance emissive shader)
- **OEM Body Geometry at Runtime (CC BY-NC-ND safe)**: `models/fl5.glb` stays byte-identical — at load time the app hides the aftermarket boxy widebody kit (`Object_36..44`), tucks rims / tires / brake discs `0.058 m` inward to the stock OEM wheel track, and runs **Vlachos 2001 curved cubic Bézier PN-Triangle tessellation** (`N=3` on the paint body shell `Object_34/35` and tires `Object_30`; `N=2` on the Coloured body trim `Object_31`, glass `Object_23` and lights `Object_14`; `Object_4/32` untouched — the same per-object N as the reference script; 35° crease-aware welded normals, barycentric UV interpolation): 111,068 scan triangles → 685,277 smooth curved triangles, matched polygon-for-polygon with the Cycles bake
- **Paint, Wheel & Livery Switcher**: Switch freely between Championship White, Rallye Red, Crystal Black, forged matte-black / silver wheels, and 7 liveries (`Taihou 4K UV`, `Factory Solid`, `N4`, `N3`, `N1`, `Utaha`, `Mai`)
- **Full Cutaway Anatomy**: K20C1 2.0T engine (red valve cover, intake manifold, turbo, intercooler), 6MT transaxle, half shafts, MacPherson front + multilink rear suspension, Brembo calipers, exhaust with blue heat-shielded header → high-flow cat → triple center-exit tips, radiator, fuel tank, battery, interior (Recaro-style seats, flat-bottom wheel, dash)
- **X-Ray & Explode View**: Fade body shell opacity 1→0.05 to reveal internals and separate all mechanical subsystems by axis; optional numbered part pins & 8-chapter interactive tour
- **Click any part**: raycaster picks labeled meshes, shows Chinese name tooltip that follows the part
- **Intro camera glide**: 3-second eased entrance on load; auto-rotate until user interacts

## Run Locally

```bash
node serve.js
# open http://localhost:8790
```

No build step, no npm install. Three.js and addons are fully vendored locally in `vendor/three/` — 100% offline-first.

## Online (GitHub Pages)

No build step needed — the repo root is the site. Once GitHub Pages is enabled on `main` (/), the model is live at:

**https://liooo0.github.io/lio-fl5-3d/**

Note: All dependencies are vendored directly in the repository; zero external network requests are required.

## Tech Notes

- Three.js r160 (ES Modules + local vendor importmap, zero external CDN dependency) with **4× hardware MSAA HalfFloat HDR** post-processing and a **35mm automotive camera lens**
- **Forzavista-style PMREM environment**: warm key light bands + opposing cool skylight fill + a 360° horizon highlight ribbon; warm showroom key directional light (shadow caster, 2048 PCFSoft) balanced by an opposing cool fill, a soft warm wrap and a cabin beauty point light
- Semi-reflective polished showroom floor (`MeshPhysicalMaterial` clearcoat) over dark satin concrete grain + **Cycles-baked raytraced ground contact shadow** (`livery/fl5_floor_ao.webp`, re-baked for the tucked OEM wheel track)
- Full **`MeshPhysicalMaterial`** automotive PBR pipeline: wet-look multi-layer clearcoat car paint (`clearcoat: 1.0`, `ior: 1.54`, `clearcoatRoughness: 0.028`) + **Cycles-baked 2K outer-envelope body AO** (`livery/taihou_fl5_ao.webp`, zero interior-jamb bleed), transparent tinted glass (`opacity 0.30`) over a Recaro-red cabin, procedural 2×2 twill carbon fiber hood vent, glowing FL5 LED white DRL & ruby-red LED taillights, forged matte-black / silver wheels, cross-drilled brake discs, piano-black aero trim, and OEM matte-black `CIVIC TYPE R` plate
- Runtime OEM geometry pipeline (`prepOemBody` + `pnSubdivideGeometry`) — hides widebody kit `Object_36..44`, tucks `Object_25..30` by `0.058 m`, and subdivides the shell with Vlachos cubic Bézier PN-Triangles (`N=3` / `N=2`, same per-object `N`, 35° crease welding and UV layout as the Cycles bake); runs in ~0.1–0.4 s at load on the **100% unmodified** `models/fl5.glb`
- Runtime 12-tile deterministic UV builder (`buildLiveryUVs`) attaching per-triangle `aLivUv` coordinates after subdivision, sampling a `4096×4096` Cycles-baked WebP atlas with 16× anisotropic filtering
- Procedural cutaway geometry (ExtrudeGeometry, CylinderGeometry, TorusGeometry, TubeGeometry, CatmullRomCurve3) + PCFSoft shadows (2048 map) + ACES Filmic tone mapping
- Native `<dialog closedby="any">` gallery lightbox with light-dismiss fallback
- rAF loop wrapped in try/catch with `window.__fl5` automated verification interface

## Liveries & Fan-Art Notice

The abstract livery styles (N4 / N3 / N1) are procedurally generated. The character itasha liveries — **Taihou / 大凤** from *Azur Lane* (© Manjuu / Yongshi / Yostar), **Utaha Kasumigaoka / 霞之丘诗羽** from *Saenai Heroine no Sodatekata* (© A-1 Pictures / Kadokawa), and **Mai Sakurajima / 樱岛麻衣** from *Seishun Buta Yarou* (© CloverWorks / Kadokawa) — are **user-made non-commercial fan-art displays only**. All character copyrights remain with their respective rights holders. Honda, Civic, and Type R remain trademarks of Honda Motor Co., Ltd.

## License

Code distributed under the [MIT License](LICENSE).

### 3D Model Attribution (CC BY-NC-ND 4.0)

The realistic exterior shell used in v3.0+ is based on ["Honda Civic Type R FL5 Custom"](https://sketchfab.com/3d-models/honda-civic-type-r-fl5-custom-407a8981be2d45a388d7280d9b931663) by **blakebella** on Sketchfab, licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).

- **BY** — blakebella is credited here and in the in-app "About" panel.
- **NC** — this project is and remains non-commercial. Commercial use of the shell model is not permitted.
- **ND** — only the unmodified original GLB (`models/fl5.glb`) is redistributed so the realistic body works out-of-the-box on GitHub Pages (runtime paint/grouping changes are code-side; the GLB mesh itself is untouched).
- Internal mechanical components (engine, turbo, transmission, suspension, exhaust) remain original procedural geometry from this project, MIT licensed.

## Disclaimer

This is an unofficial, non-commercial fan project. It is not affiliated with, sponsored, or endorsed by Honda Motor Co., Ltd. Honda, Civic, and Type R are trademarks of Honda Motor Co., Ltd. The FL5 shell mesh by blakebella is a fan-made replica; all mechanical internals are original procedural approximations built for illustration purposes.

## Verification

See [VERIFICATION.md](VERIFICATION.md) for full automated Playwright verification results (console errors, WebGL check, screenshots, feature probes).

The v36 showroom upgrade ships with **`verify_showroom.py`** — a Playwright acceptance run (0 console errors, OEM geometry: 9 widebody objects hidden / 6 wheel parts tucked / PN `N=3`·`N=2` triangle counts, Forzavista materials: `clearcoat 1.0` + `ior 1.54`, transparent glass, red seats, warm key + cool fill, interaction regression across 7 liveries, and a deterministic 6-view capture that writes `shots/taihou-3d-6view.jpg`):

```bash
node serve.js &
/usr/bin/python3 verify_showroom.py      # 22/22 checks + six-view sheet
/usr/bin/python3 shots_capture.py       # refresh the release shots
```

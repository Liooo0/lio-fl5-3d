# Honda Civic Type R FL5 · 3D Cutaway & Custom Itasha Showcase

An interactive 3D cutaway & custom itasha livery showcase of the **Honda Civic Type R (FL5)** built with **Three.js** — featuring a **4K Cycles UV-baked Taihou (*Azur Lane*) full-body wrap**, interactive 6-view studio render gallery, X-Ray cutaway anatomy, explode view, paint/wheel switcher, and 100% offline-first vendored runtime.

**Live Demo**: **https://liooo0.github.io/lio-fl5-3d/**

![Taihou FL5 3D Exterior](shots/shot-exterior-release.png)
![Taihou FL5 3D Six Views](shots/taihou-3d-6view.jpg)
![Engine Bay](shots/shot-engine-release.png)
![Chassis](shots/shot-chassis-release.png)
![Cabin](shots/shot-cabin-release.png)

## Features

- **4K UV-Baked Taihou Itasha Wrap (Default Showcase)**: Full-body asymmetric custom livery baked as a `4096×4096` 12-tile WebP atlas (`livery/taihou_fl5_4k.webp`, 1.1 MB) in Blender 4.2 Cycles OptiX and mapped onto the unmodified FL5 body at runtime (`aLivUv` custom attribute across 164k triangles):
  - **Driver Left**: Campus Taihou + cat + front fender chibi + `TAIHOU` quarter graphic + wing endplate & mirror wing emblems
  - **Passenger Right**: Bunny Taihou + cherry blossom watermark + front fender chibi + wing endplate & mirror wing emblems
  - **Hood & Roof**: Taihou μ fan + gold staves + `TAIHOU RACING` aligned around the carbon hood vent + roof red/black/white/gold V-chevron aligned around the shark-fin antenna
  - **Rear & Ducktail**: White/black/champagne-gold (`#C6A36A`) bumper with 5-petal golden sakura + 9-chibi Taihou ducktail strip (`2+2+1+2+2`)
- **Quick Camera Angles & Studio Render Lightbox**: One-click `3/4`, `左侧`, `右侧`, `俯视`, `车尾` camera presets plus an interactive 6-view finalized studio render modal (`🖼 痛车定稿六视角`)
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
- Custom **Automotive Light-Tunnel Studio PMREM** environment + dark satin concrete showroom floor + **Cycles-baked raytraced ground contact shadow** (`livery/fl5_floor_ao.webp`)
- Full **`MeshPhysicalMaterial`** automotive PBR pipeline: multi-layer clearcoat car paint (`clearcoat: 1.0`) + **Cycles-baked 2K raytraced body AO** (`livery/taihou_fl5_ao.webp`), crystal dark-tinted glass, procedural 2×2 twill carbon fiber hood vent, glowing FL5 LED white DRL & ruby-red taillight blades, piano-black aero trim, and OEM matte-black `CIVIC TYPE R` plate
- Runtime 12-tile deterministic UV builder (`buildLiveryUVs`) attaching per-triangle `aLivUv` coordinates onto the **100% unmodified** `models/fl5.glb` at load time, sampling a `4096×4096` Cycles-baked WebP atlas with 16× anisotropic filtering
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

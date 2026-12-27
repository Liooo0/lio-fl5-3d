#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36 展厅升级验收 — Playwright 六视角验证 + 六视角拼图。

用法:
  node serve.js &                       # 先起本地服务(默认 http://127.0.0.1:8790)
  /usr/bin/python3 verify_showroom.py   # 跑验收断言 + 重拍六视角 + 写 shots/taihou-3d-6view.jpg

断言项:
  1. 页面 0 console error / 0 pageerror / __fl5.errs 为空
  2. OEM 几何: Object_36..44 宽体已隐藏; 四轮/刹车盘内收 0.058m; PN 细分 N=3/N=2 三角数
  3. Forzavista 材质: clearcoat 1.0 / ior 1.54 湿漆、透明车窗、红色座椅、半反光地面
  4. 贴图: 4K livery(4096²) + 2K AO + 地面接触影 全部加载
  5. 交互: 7 套涂装 / 车漆 / 轮毂 / X光 / 爆炸 / 程序化外壳切换 全程无报错
"""
import json
import os
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "shots")
URL = os.environ.get("FL5_URL", "http://127.0.0.1:8790")
W, H = 1600, 900
VIEWS = ["exterior", "left", "right", "top", "hood", "rear"]

# 与 app.js OEM_PN / bake_oem_all.py 一致
EXPECT_PN = {
    "Object_34": (3, 40419, 363771),
    "Object_35": (3, 1882, 16938),
    "Object_30": (3, 5900, 53100),
    "Object_31": (2, 36022, 144088),
    "Object_23": (2, 7084, 28336),
    "Object_14": (2, 19761, 79044),
}
EXPECT_WIDEBODY = [f"Object_{i}" for i in range(36, 45)]
EXPECT_TUCK = ["Object_25", "Object_26", "Object_27", "Object_28", "Object_29", "Object_30"]

FAILS = []
CHECKS = []


def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), detail))
    if not cond:
        FAILS.append(f"{name} :: {detail}")
    print(("  ✅ " if cond else "  ❌ ") + name + (f"  [{detail}]" if detail else ""))


def launch(pw):
    try:
        return pw.chromium.launch(args=["--use-gl=angle", "--enable-unsafe-swiftshader"])
    except Exception:
        return pw.chromium.launch(channel="chrome", args=["--use-gl=angle", "--enable-unsafe-swiftshader"])


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="fl5_verify_")
    console_errs, page_errs, console_warns = [], [], []
    with sync_playwright() as pw:
        b = launch(pw)
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.on("console", lambda m: (console_errs if m.type == "error" else console_warns if m.type == "warning" else []).append(m.text[:300]))
        pg.on("pageerror", lambda e: page_errs.append(str(e)[:300]))
        pg.goto(URL, wait_until="load")
        pg.wait_for_function("window.__fl5 && window.__fl5.phase === 'ready'", timeout=120_000)
        pg.wait_for_function("window.__fl5.shellMode === 'glb' && window.__fl5.stats.bodyAoReady === true", timeout=180_000)
        pg.wait_for_function("window.__fl5.stats.liveryTex && window.__fl5.stats.liveryTex[0] === 4096", timeout=60_000)
        # 停掉入场自动旋转 → 六视角可复现
        pg.evaluate("document.querySelector('canvas').dispatchEvent(new WheelEvent('wheel'))")
        pg.wait_for_timeout(1500)

        print("\n[1] 运行健康")
        stats = pg.evaluate("JSON.parse(JSON.stringify(__fl5.stats))")
        audit = pg.evaluate("__fl5.api.audit()")
        check("console error == 0", len(console_errs) == 0, str(console_errs[:3]))
        check("pageerror == 0", len(page_errs) == 0, str(page_errs[:3]))
        check("__fl5.errs 为空", pg.evaluate("__fl5.errs.length") == 0, str(pg.evaluate("__fl5.errs")))
        check("网页主流程 GLB 壳已接管", pg.evaluate("__fl5.shellMode") == "glb")
        check("4K livery 已加载", stats.get("liveryTex") == [4096, 4096], str(stats.get("liveryTex")))
        check("2K AO 已加载", stats.get("bodyAoReady") is True)
        check("地面接触影已加载 (1024² webp + 对齐 4×7 m 平面)", stats.get("floorAoReady") is True and stats.get("floorAoSize") == [1024, 1024] and bool(stats.get("floorBlob")),
              json.dumps({"ao": stats.get("floorAoSize"), "blob": stats.get("floorBlob")}))
        print(f"     tris(渲染统计)={stats.get('tris')}  fps≈{stats.get('fps')}  console_warn={len(console_warns)}")

        print("\n[2] OEM 几何 (运行时 PN / 隐藏宽体 / 轮距内收)")
        ob = audit.get("oemBody") or {}
        check("宽体 Object_36..44 全部隐藏", sorted(ob.get("hidden", [])) == EXPECT_WIDEBODY, str(ob.get("hidden")))
        tucked = ob.get("tucked", {})
        check("四轮+刹车盘 6 件均内收顶点", all(tucked.get(n, 0) > 1000 for n in EXPECT_TUCK), json.dumps(tucked))
        pn = ob.get("pn", {})
        ok = True
        for n, (N, tin, tout) in EXPECT_PN.items():
            r = pn.get(n) or {}
            if r.get("n") != N or r.get("inTris") != tin or r.get("outTris") != tout:
                ok = False
        check("PN 细分参数与烘焙一致 (N=3/N=2)", ok, json.dumps({k: (v['n'], v['outTris']) for k, v in pn.items()}))
        print(f"     PN 运行时耗时 {ob.get('ms')} ms")

        print("\n[3] Forzavista 材质")
        paint = audit.get("paint", [])
        check("车漆 clearcoat=1.0 / ior=1.54", all(abs(m.get("cc", 0) - 1.0) < 1e-6 and abs(m.get("ior", 0) - 1.54) < 1e-6 for m in paint) and len(paint) >= 3,
              json.dumps([(m["n"], m["cc"], m["ior"]) for m in paint]))
        glass = audit.get("glass", [])
        outer = next((m for m in glass if m["n"].startswith("Window_")), None)
        check("车窗透明 (opacity<=0.35)", bool(outer) and outer.get("op", 1) <= 0.35, str(outer))
        seats = audit.get("interior", [])
        red = [m for m in seats if m.get("col") in ("#bb1723", "#98121b")]
        check("红色座椅材质已着色", len(red) >= 2, json.dumps([(m["n"], m["col"]) for m in seats]))
        floor = audit.get("floor", {})
        check("半反光展厅地面 (clearcoat>0)", floor.get("clearcoat", 0) > 0, json.dumps(floor))
        lights = audit.get("lights", {})
        kp, fp = lights["key"]["p"], lights["fill"]["p"]
        check("暖光主灯 + 冷色对向补光",
              lights["key"]["col"] == "#ffdfc2" and lights["fill"]["col"] == "#a8c6ff"
              and all(abs(a - b) < 1e-6 for a, b in zip(kp, [5.0, 8.0, 4.6]))
              and all(abs(a - b) < 1e-6 for a, b in zip(fp, [-5.6, 3.6, -4.2]))
              and kp[0] * fp[0] + kp[2] * fp[2] < 0, json.dumps(lights))
        cp = lights["cabin"]["p"]
        check("座舱补光已定位到座椅 (非回退初值)",
              lights["cabin"]["i"] > 0 and abs(cp[0]) < 0.2 and 0.3 < cp[1] < 1.2 and -0.4 < cp[2] < 0.5 and abs(cp[2] + 0.15) > 0.05,
              json.dumps(lights["cabin"]))

        print("\n[4] 交互回归 (涂装 / 车漆 / 轮毂 / X光 / 爆炸 / 外壳切换)")
        api = "__fl5.api"
        for name in ["off", "n4", "n3", "n1", "utaha", "mai", "taihou"]:
            pg.evaluate(f"{api}.setLivery('{name}')")
            try:
                pg.wait_for_function(f"__fl5.stats.livery === '{name}'", timeout=15_000)   # 贴图真正载入/套用后才置位
                ok_n = pg.evaluate(f"{api}.getLivery()") == name
            except Exception:
                ok_n = False
            if not ok_n:
                check(f"setLivery({name})", False, pg.evaluate(f"{api}.getLivery()"))
        livery_state = pg.evaluate("JSON.stringify({livery: __fl5.stats.livery, errs: __fl5.errs.slice()})")
        check("7 套涂装切换无异常 (全部纹理载入完成)", pg.evaluate("__fl5.stats.livery") == "taihou" and pg.evaluate("__fl5.errs.length") == 0, livery_state)
        pg.evaluate(f"{api}.setPaint('white'); {api}.setWheel('silver')")
        pg.wait_for_timeout(300)
        check("车漆/轮毂切换", pg.evaluate(f"{api}.getPaint()") == "white" and pg.evaluate(f"{api}.getWheel()") == "silver",
              pg.evaluate(f"JSON.stringify([{api}.getPaint(), {api}.getWheel()])"))
        pg.evaluate(f"{api}.setPaint('red'); {api}.setWheel('black')")
        pg.evaluate(f"{api}.setXray(0.9); {api}.setExplode(0.6)")
        pg.wait_for_timeout(300)
        pg.evaluate(f"{api}.setXray(0); {api}.setExplode(0)")
        sm = pg.evaluate(f"{api}.toggleShellMode()")
        pg.wait_for_timeout(300)
        sm2 = pg.evaluate(f"{api}.toggleShellMode()")
        check("X光/爆炸/外壳切换无异常", pg.evaluate("__fl5.errs.length") == 0 and sm == "procedural" and sm2 == "glb", f"{sm}->{sm2}")
        pg.wait_for_timeout(800)

        print("\n[5] 六视角截图 (3/4 · 左 · 右 · 俯视 · 机盖 · 车尾)")
        for v in VIEWS:
            pg.evaluate(f"{api}.setView('{v}')")
            pg.wait_for_timeout(1700)
            pg.screenshot(path=os.path.join(tmp, f"{v}.png"))
            print(f"     captured {v}")
        check("六视角渲染无新增错误", pg.evaluate("__fl5.errs.length") == 0 and len(console_errs) == 0 and len(page_errs) == 0,
              f"errs={pg.evaluate('__fl5.errs.length')} console={len(console_errs)} page={len(page_errs)}")
        b.close()

    # 六视角 3×2 拼图 → shots/taihou-3d-6view.jpg (2400×900)
    try:
        from PIL import Image, ImageChops, ImageStat
        tile = (800, 450)
        sheet = Image.new("RGB", (tile[0] * 3, tile[1] * 2), (7, 9, 13))
        stds, thumbs = {}, {}
        for i, v in enumerate(VIEWS):
            im = Image.open(os.path.join(tmp, f"{v}.png")).convert("RGB")
            stds[v] = round(sum(ImageStat.Stat(im).stddev) / 3, 1)
            thumbs[v] = im.resize((200, 112), Image.BILINEAR)
            sheet.paste(im.resize(tile, Image.LANCZOS), ((i % 3) * tile[0], (i // 3) * tile[1]))
        sheet_path = os.path.join(OUT, "taihou-3d-6view.jpg")
        sheet.save(sheet_path, quality=90)
        print(f"\n  📸 六视角拼图 → {os.path.relpath(sheet_path, ROOT)} ({sheet.size[0]}x{sheet.size[1]}, {os.path.getsize(sheet_path)//1024} KB)")
        # 每格必须有内容 (非空白/非纯色) 且两两不同 (视角没拍重)
        check("六视角截图非空白", all(v > 8 for v in stds.values()), json.dumps(stds))
        diffs = {}
        for i, a in enumerate(VIEWS):
            for b2 in VIEWS[i + 1:]:
                d = ImageChops.difference(thumbs[a], thumbs[b2])
                diffs[f"{a}~{b2}"] = round(sum(ImageStat.Stat(d).mean) / 3, 1)
        check("六视角截图互不相同", min(diffs.values()) > 2.5, f"min={min(diffs.values())} " + json.dumps(diffs))
    except Exception as e:
        FAILS.append(f"montage: {e}")
        print("montage failed:", e)

    print(f"\n{'='*56}\n结果: {sum(1 for _, ok, _ in CHECKS if ok)}/{len(CHECKS)} 通过, {len(FAILS)} 失败")
    if FAILS:
        for f in FAILS:
            print("  FAIL:", f)
        sys.exit(1)


if __name__ == "__main__":
    main()

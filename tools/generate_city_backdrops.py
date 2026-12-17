"""Generate 6 crisp 2048x512 seamless 360-degree city horizon panorama backdrops
(RGBA PNG with clean top-sky alpha fade) + 1 soft cloud sky-dome texture.

- Wageningen, Beijing, Shanghai, Kunming: built from photorealistic AI landscape
  photographs, enhanced for vivid daylight color & seamless 360 horizontal wrap.
- Almeria & Leamington: high-res 2048x512 richly textured vivid horizon panoramas
  with Mediterranean terracotta/greenhouse-sea and Great Lakes pine/autumn colors.
"""
from __future__ import annotations

import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

OUT_DIR = r"c:\Users\kyle\greenhouse simulation\docs\site\vendor"
BRAIN_DIR = r"C:\Users\kyle\.gemini\antigravity\brain\224a0758-706b-4904-8a60-c28a6d704847"

AI_SOURCES = {
    "bg_wageningen.png": (os.path.join(BRAIN_DIR, "dutch_polder_horizon_backdrop_1796919554954.jpg"), 0.24, 0.90, 0.44),
    "bg_beijing.png":    (os.path.join(BRAIN_DIR, "beijing_panoramic_landscape_1796952729877.jpg"), 0.16, 0.88, 0.40),
    "bg_shanghai.png":   (os.path.join(BRAIN_DIR, "shanghai_farmland_skyline_1796952763481.jpg"), 0.16, 0.88, 0.40),
    "bg_kunming.png":    (os.path.join(BRAIN_DIR, "kunming_plateau_landscape_1796952799436.jpg"), 0.16, 0.88, 0.42),
}

W, H = 2048, 512


def make_seamless_horizontal(arr: np.ndarray, blend_frac: float = 0.05) -> np.ndarray:
    h, w, c = arr.shape
    bw = max(12, int(w * blend_frac))
    out = arr.copy()
    t = np.linspace(0.0, 1.0, bw, dtype=np.float32)[None, :, None]
    smooth = t * t * (3.0 - 2.0 * t)
    left = arr[:, :bw, :]
    right = arr[:, -bw:, :]
    out[:, :bw, :] = right * (1.0 - smooth) + left * smooth
    out[:, -bw:, :] = right * (1.0 - smooth) + left * smooth
    return out


def build_from_ai_photo(out_name: str, src_path: str, crop_top: float, crop_bot: float, fade_end: float):
    im = Image.open(src_path).convert("RGB")
    # Boost natural daylight vibrancy & crispness slightly so it pops cleanly in Three.js ACESFilmic
    im = ImageEnhance.Color(im).enhance(1.18)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = ImageEnhance.Sharpness(im).enhance(1.15)

    iw, ih = im.size
    crop = im.crop((0, int(ih * crop_top), iw, int(ih * crop_bot)))
    half = crop.resize((W // 2, H), Image.Resampling.LANCZOS)
    mir = half.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    pan = Image.new("RGB", (W, H))
    pan.paste(half, (0, 0))
    pan.paste(mir, (W // 2, 0))
    arr = make_seamless_horizontal(np.asarray(pan, dtype=np.float32), 0.04)

    # Smooth alpha fade in upper sky only (keep skyline, mountains, buildings & ground 100% opaque!)
    y_norm = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    alpha = np.clip((y_norm - 0.08) / max(0.12, fade_end - 0.08), 0.0, 1.0)
    alpha = alpha * alpha * (3.0 - 2.0 * alpha)
    alpha_2d = np.broadcast_to(alpha, (H, W))

    rgba = np.dstack([arr, alpha_2d * 255.0]).astype(np.uint8)
    out = Image.fromarray(rgba, mode="RGBA")
    out.save(os.path.join(OUT_DIR, out_name), optimize=True)


def periodic_fbm_1d(n: int, octaves: int = 6, seed: int = 42, base_freq: int = 2) -> np.ndarray:
    rng = np.random.default_rng(seed)
    x = np.linspace(0.0, 2.0 * math.pi, n, endpoint=False)
    y = np.zeros(n, dtype=np.float32)
    amp = 0.55
    freq = base_freq
    for _ in range(octaves):
        phase = rng.uniform(0, 2.0 * math.pi)
        y += amp * np.sin(freq * x + phase)
        phase2 = rng.uniform(0, 2.0 * math.pi)
        y += (amp * 0.45) * np.cos((freq + 1) * x + phase2)
        freq *= 2
        amp *= 0.50
    return (y - y.min()) / max(1e-6, y.max() - y.min())


def periodic_fbm_2d(h: int, w: int, seed: int = 7) -> np.ndarray:
    rng = np.random.default_rng(seed)
    white = rng.standard_normal((h, w))
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.fftfreq(w)[None, :]
    r = np.sqrt(fx ** 2 + (fy * 1.4) ** 2)
    r[0, 0] = 1.0
    spectrum = np.fft.fft2(white) / (r ** 1.65)
    spectrum[0, 0] = 0.0
    cutoff = np.exp(-((r * 28.0) ** 2))
    field = np.fft.ifft2(spectrum * cutoff).real
    return ((field - field.min()) / max(1e-6, field.max() - field.min())).astype(np.float32)


def draw_textured_ridge(canvas: Image.Image, profile: np.ndarray, base_y: int, height_px: int,
                        col_top: tuple[int, int, int], col_bot: tuple[int, int, int], tex_seed: int):
    w, h = canvas.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    pts = [(x, int(base_y - profile[x] * height_px)) for x in range(w)]
    pts += [(w - 1, h), (0, h)]
    draw.polygon(pts, fill=(*col_bot, 255))
    arr = np.asarray(overlay, dtype=np.float32)
    ys = np.arange(h, dtype=np.float32)[:, None]
    ridge_y = (base_y - profile * height_px)[None, :]
    t = np.clip((ys - ridge_y) / max(12.0, height_px * 1.1), 0.0, 1.0)
    tex = periodic_fbm_2d(h, w, seed=tex_seed)
    mask = arr[..., 3] > 0
    for ch in range(3):
        grad = col_top[ch] * (1.0 - t) + col_bot[ch] * t
        shaded = grad * (0.84 + 0.32 * tex)
        arr[..., ch] = np.where(mask, np.clip(shaded, 0, 255), arr[..., ch])
    canvas.alpha_composite(Image.fromarray(arr.astype(np.uint8), mode="RGBA"))


def make_vivid_canvas(sky_horizon: tuple[int, int, int], g_top: tuple[int, int, int], g_bot: tuple[int, int, int], hy_frac: float) -> Image.Image:
    arr = np.zeros((H, W, 4), dtype=np.float32)
    hy = int(H * hy_frac)
    for y in range(H):
        if y < hy:
            t = y / max(1, hy)
            arr[y, :, :3] = sky_horizon
            arr[y, :, 3] = (t ** 2.0) * 215.0
        else:
            t = (y - hy) / max(1, H - hy - 1)
            for c in range(3):
                arr[y, :, c] = g_top[c] * (1.0 - t) + g_bot[c] * t
            arr[y, :, 3] = 255.0
    return Image.fromarray(arr.astype(np.uint8), mode="RGBA")


def build_almeria():
    """Vivid sunlit Mediterranean Andalusia: golden-ochre Sierra Nevada ridges, white Mar de Plástico greenhouses, olive groves."""
    im = make_vivid_canvas((235, 224, 198), (194, 146, 88), (156, 108, 56), 0.56)
    p1 = periodic_fbm_1d(W, octaves=6, seed=808, base_freq=2)
    p2 = periodic_fbm_1d(W, octaves=6, seed=909, base_freq=4)
    draw_textured_ridge(im, p1, int(H * 0.55), 145, (186, 152, 128), (150, 114, 88), 181)
    draw_textured_ridge(im, p2, int(H * 0.565), 85, (198, 142, 92), (146, 98, 58), 182)

    # Shimmering white Almeria plastic greenhouse sea along the valley floor
    gh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(gh)
    hy = int(H * 0.56)
    rng = np.random.default_rng(44)
    for i in range(68):
        gx = int(i * (W / 68.0))
        gw = int(rng.integers(20, 38))
        g_h = int(rng.integers(8, 16))
        d.rectangle([gx, hy - g_h + 6, gx + gw, hy + 14], fill=(248, 246, 240, 245), outline=(188, 184, 174, 220))
        d.line([(gx, hy - g_h + 6), (gx + gw, hy - g_h + 6)], fill=(255, 255, 255, 255), width=2)
    im.alpha_composite(gh)

    # Rich green olive groves & warm terracotta ridges in foreground band
    olives = periodic_fbm_1d(W, octaves=6, seed=911, base_freq=28)
    draw_textured_ridge(im, olives, int(H * 0.61), 22, (88, 118, 52), (58, 86, 36), 183)

    arr = np.asarray(im, dtype=np.float32)
    noise = periodic_fbm_2d(H, W, seed=88)
    y_norm = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    gmask = np.clip((y_norm - 0.58) / 0.14, 0.0, 1.0)
    arr[..., :3] = np.clip(arr[..., :3] * (1.0 + (noise[..., None] - 0.5) * 0.24 * gmask[..., None]), 0, 255)
    top_fade = np.clip(y_norm / 0.14, 0.0, 1.0)
    arr[..., 3] *= top_fade
    Image.fromarray(arr.astype(np.uint8), mode="RGBA").save(os.path.join(OUT_DIR, "bg_almeria.png"), optimize=True)


def build_leamington():
    """Vivid Ontario Great Lakes: deep cobalt Lake Erie, lush pine & golden-maple treeline, silver farm silos, rich farmland."""
    im = make_vivid_canvas((196, 224, 248), (82, 134, 58), (54, 98, 38), 0.56)
    hy = int(H * 0.55)

    # Vibrant sunlit Lake Erie blue horizon water band with sun glints
    lake = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lake)
    dl.rectangle([0, hy - 14, W, hy + 24], fill=(48, 126, 188, 255))
    dl.rectangle([0, hy - 14, W, hy - 4], fill=(82, 158, 214, 255))
    for i in range(180):
        x0 = (i * 59) % W
        y0 = hy - 8 + (i % 22)
        dl.line([(x0, y0), (x0 + 24, y0)], fill=(210, 238, 255, 165), width=2)
    im.alpha_composite(lake)

    # Distant evergreen pines + warm Canadian maple foliage clusters
    p_pine = periodic_fbm_1d(W, octaves=6, seed=1111, base_freq=26)
    draw_textured_ridge(im, p_pine, int(H * 0.58), 58, (34, 92, 46), (22, 62, 32), 191)
    p_maple = periodic_fbm_1d(W, octaves=5, seed=1212, base_freq=18)
    draw_textured_ridge(im, p_maple, int(H * 0.595), 32, (196, 118, 42), (118, 86, 36), 192)

    # Crisp farm silos & red barns along Ontario agricultural horizon
    farm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    df = ImageDraw.Draw(farm)
    for bx in [360, 1240, 1780]:
        # Red barn
        df.rectangle([bx, hy - 22, bx + 44, hy + 16], fill=(168, 44, 38, 255))
        df.polygon([(bx - 4, hy - 22), (bx + 22, hy - 40), (bx + 48, hy - 22)], fill=(96, 42, 38, 255))
        # Twin silver grain silos
        for sx in [bx + 52, bx + 68]:
            df.rectangle([sx, hy - 54, sx + 13, hy + 16], fill=(212, 220, 228, 255), outline=(140, 152, 164, 255))
            df.ellipse([sx, hy - 61, sx + 13, hy - 47], fill=(232, 238, 244, 255))
    im.alpha_composite(farm)

    arr = np.asarray(im, dtype=np.float32)
    noise = periodic_fbm_2d(H, W, seed=99)
    y_norm = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    gmask = np.clip((y_norm - 0.58) / 0.14, 0.0, 1.0)
    arr[..., :3] = np.clip(arr[..., :3] * (1.0 + (noise[..., None] - 0.5) * 0.24 * gmask[..., None]), 0, 255)
    top_fade = np.clip(y_norm / 0.14, 0.0, 1.0)
    arr[..., 3] *= top_fade
    Image.fromarray(arr.astype(np.uint8), mode="RGBA").save(os.path.join(OUT_DIR, "bg_leamington.png"), optimize=True)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    for out_name, (src_path, ct, cb, fe) in AI_SOURCES.items():
        build_from_ai_photo(out_name, src_path, ct, cb, fe)
    build_almeria()
    build_leamington()
    for f in ["bg_wageningen.png", "bg_beijing.png", "bg_shanghai.png", "bg_kunming.png", "bg_almeria.png", "bg_leamington.png"]:
        p = os.path.join(OUT_DIR, f)
        print(f"{f}: {os.path.getsize(p):,} bytes")

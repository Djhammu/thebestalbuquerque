"""Process a user-supplied logo file into the site's transparent lockup +
favicon PNGs.

Usage:
  python3 scripts/make-logo.py [src] [out_prefix]
Defaults: src = the first (cream) logo, out_prefix = "" (logo-full.png).
For the second (black-background, already-transparent) logo:
  python3 scripts/make-logo.py ~/workspace/user/media_library/image/Untitled_design__1.png v2
  -> public/assets/images/logo-full-v2.png, favicon-32-v2.png,
     apple-touch-icon-180-v2.png

- If the source is already transparent (alpha 0 at the corners), the alpha
  channel is used as-is (no flood fill).
- Otherwise the background is removed with a flood fill from the image
  border (scipy), so enclosed areas like the mountain facets and letter
  counters stay opaque, with soft anti-aliased edges.
- The PNGs are uploaded to R2 (the GitHub push connector is text-only and
  cannot carry binaries) and referenced by R2 URL in build.py.
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

DEFAULT_SRC = "/home/hatch/workspace/user/media_library/image/image-c979e3a1.png"
OUT_DIR = "public/assets/images"


def remove_bg(rgb: np.ndarray) -> np.ndarray:
    """Return an RGBA array with the border-connected background transparent."""
    bg = np.median(
        np.concatenate(
            [rgb[0, :, :], rgb[-1, :, :], rgb[:, 0, :], rgb[:, -1, :]], axis=0
        ),
        axis=0,
    )
    dist = np.linalg.norm(rgb.astype(np.float32) - bg.astype(np.float32), axis=2)
    close = dist < 30
    labeled, _ = ndimage.label(close)
    border_labels = set(np.unique(labeled[0, :])) | set(
        np.unique(labeled[-1, :])
    ) | set(np.unique(labeled[:, 0])) | set(np.unique(labeled[:, -1]))
    border_labels.discard(0)
    bg_mask = np.isin(labeled, list(border_labels))

    alpha = np.ones(dist.shape, dtype=np.float32)
    alpha[bg_mask] = 0.0
    # soft edge: within 2px of the background, blend by colour distance
    edge = ndimage.binary_dilation(bg_mask, iterations=2) & ~bg_mask
    alpha[edge] = np.clip((dist[edge] - 4.0) / 24.0, 0.0, 1.0)
    rgba = np.dstack([rgb, (alpha * 255).astype(np.uint8)])
    return rgba


def bbox_of(alpha: np.ndarray, thresh: float = 0.05) -> tuple:
    ys, xs = np.where(alpha > thresh * 255)
    return xs.min(), ys.min(), xs.max(), ys.max()


def main() -> None:
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC
    prefix = sys.argv[2] if len(sys.argv) > 2 else ""
    suffix = f"-{prefix}" if prefix else ""
    img = Image.open(src)
    if img.mode == "RGBA" and np.asarray(img)[0, 0, 3] == 0:
        # already transparent (e.g. the black-background export): use the
        # alpha channel as-is, no flood fill
        rgba = np.asarray(img)
        rgb = rgba[:, :, :3]
    else:
        rgb = np.asarray(img.convert("RGB"))
        rgba = remove_bg(rgb)
    alpha = rgba[:, :, 3]
    x0, y0, x1, y1 = bbox_of(alpha)
    pad = 6
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(rgb.shape[1] - 1, x1 + pad), min(rgb.shape[0] - 1, y1 + pad)
    full = Image.fromarray(rgba[y0 : y1 + 1, x0 : x1 + 1], mode="RGBA")
    full.save(f"{OUT_DIR}/logo-full{suffix}.png")
    print(f"full lockup: {full.size} (crop x{x0}-{x1} y{y0}-{y1})")

    # Icon block = rows from the top down to the FIRST near-empty band after
    # the first dense rows (the gap between the mountain/sun mark and the
    # THE BEST wordmark). Do NOT take the longest empty run: the trailing
    # emptiness below ALBUQUERQUE is longer and would swallow the text.
    sub = alpha[y0 : y1 + 1, x0 : x1 + 1]
    row_density = (sub > 13).mean(axis=1)
    dense_start = next(i for i, d in enumerate(row_density) if d > 0.05)
    icon_bottom = None
    run = 0
    for i in range(dense_start, len(row_density)):
        if row_density[i] < 0.02:
            run += 1
            if run >= 8:
                icon_bottom = i - run + 1
                break
        else:
            run = 0
    icon_h = icon_bottom if icon_bottom else int(full.size[1] * 0.45)
    icon = full.crop((0, 0, full.size[0], icon_h))
    # square favicon mark: the arc + centre peak (the terracotta bbox, grown
    # a little) centred on a transparent square canvas, so the arc is never
    # clipped and the mark stays legible at 32px
    icon_rgb = np.asarray(icon)[:, :, :3].astype(np.int16)
    icon_a = np.asarray(icon)[:, :, 3]
    terra = (
        (icon_rgb[:, :, 0] - icon_rgb[:, :, 2] > 70)
        & (icon_rgb[:, :, 0] > 150)
        & (icon_a > 13)
    )
    tys, txs = np.where(terra)
    mx0, mx1 = max(0, txs.min() - 12), min(icon.size[0], txs.max() + 13)
    region = icon.crop((mx0, 0, mx1, icon.size[1]))
    side = region.size[0]
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(region, (0, (side - region.size[1]) // 2), region)
    mark = canvas
    mark512 = mark.resize((512, 512), Image.LANCZOS)
    mark512.resize((180, 180), Image.LANCZOS).save(
        f"{OUT_DIR}/apple-touch-icon-180{suffix}.png"
    )
    mark512.resize((32, 32), Image.LANCZOS).save(f"{OUT_DIR}/favicon-32{suffix}.png")
    print(f"icon block: {icon.size}, favicon mark square: {mark.size}")


if __name__ == "__main__":
    main()

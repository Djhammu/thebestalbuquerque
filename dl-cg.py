import sys, os, hashlib, mimetypes, shutil, subprocess
from PIL import Image
import io

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
SCRATCH = os.path.expanduser("~/.tmp-cg")
DEST = os.path.expanduser("~/workspace/thebestalbuquerque/public/assets/images")

def slugify(s):
    s = s.lower()
    out = []
    for ch in s:
        if ch.isalnum():
            out.append(ch)
        elif ch in " -_":
            out.append("-")
    slug = "".join(out)
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")

def download(url, name, no_referer=False):
    slug = slugify(name)
    md5 = hashlib.md5(url.encode()).hexdigest()[:8]
    tmp = os.path.join(SCRATCH, slug + "-" + md5 + ".tmp")
    cmd = ["curl", "-sSL", "--connect-timeout", "15", "--max-time", "60",
           "-A", UA, "-H", "Accept: image/png,image/jpeg,image/gif,image/webp,image/*;q=0.5"]
    if not no_referer:
        cmd += ["-H", "Referer: " + REFERER]
    cmd += ["-o", tmp, url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(tmp):
        raise RuntimeError(f"curl failed rc={r.returncode}: {r.stderr[:200]}")
    size = os.path.getsize(tmp)
    if size <= 1000:
        raise RuntimeError(f"too small: {size} bytes")
    # detect type via PIL
    try:
        im = Image.open(tmp)
        im.verify()
        fmt = Image.open(tmp).format
    except Exception as e:
        raise RuntimeError(f"not a valid image: {e}")
    extmap = {"JPEG": "jpg", "PNG": "png", "WEBP": "webp", "GIF": "gif"}
    ext = extmap.get(fmt)
    if not ext:
        raise RuntimeError(f"unsupported format {fmt}")
    fn = f"{slug}-{md5}.{ext}"
    dest = os.path.join(DEST, fn)
    shutil.move(tmp, dest)
    # resize if over ~500KB
    size = os.path.getsize(dest)
    if size > 500_000:
        im = Image.open(dest)
        if im.mode in ("RGBA", "LA", "P") and ext == "jpg":
            im = im.convert("RGB")
        im.thumbnail((800, 800))
        im.save(dest, quality=82)
        size = os.path.getsize(dest)
        if size > 500_000 and ext == "png":
            im2 = Image.open(dest).convert("RGB")
            fn = fn[:-4] + ".jpg"
            dest2 = os.path.join(DEST, fn)
            im2.save(dest2, "JPEG", quality=82)
            os.remove(dest)
            dest = dest2
            size = os.path.getsize(dest)
    im = Image.open(dest)
    print(f"OK {fn} {im.size[0]}x{im.size[1]} {size} bytes")
    return fn

if __name__ == "__main__":
    url, name = sys.argv[1], sys.argv[2]
    no_ref = len(sys.argv) > 3 and sys.argv[3] == "noref"
    download(url, name, no_ref)

#!/usr/bin/env python3
"""Download one image via curl with browser UA + Referer, validate, resize, place.
Usage: download-bs.py <slug> <url>
Writes to public/assets/images/<slug>-<md5(url)[:8]>.<ext-from-content-type>
Prints the filename on success."""
import hashlib, os, shutil, subprocess, sys, tempfile
from PIL import Image

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
REFERER = 'https://the-best-albuquerque.pages.dev/'
DEST = os.path.expanduser('~/workspace/thebestalbuquerque/public/assets/images')
EXT = {'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'image/gif': 'gif'}

def main():
    slug, url = sys.argv[1], sys.argv[2]
    fd, tmp = tempfile.mkstemp(prefix='budl-', dir='/tmp')
    os.close(fd)
    try:
        r = subprocess.run(['curl', '-fsSL', '--connect-timeout', '15', '--max-time', '90',
                            '-A', UA, '-H', 'Referer: ' + REFERER, '-o', tmp, url],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print('FAIL curl rc=%d %s' % (r.returncode, r.stderr.strip()[:200])); return 1
        size = os.path.getsize(tmp)
        if size < 1000:
            print('FAIL too small %d bytes' % size); return 1
        # content type via file magic + PIL
        im = Image.open(tmp); im.load()
        fmt = im.format
        ext = {'JPEG': 'jpg', 'PNG': 'png', 'WEBP': 'webp', 'GIF': 'gif'}.get(fmt)
        if not ext:
            print('FAIL unsupported format %s' % fmt); return 1
        h = hashlib.md5(url.encode()).hexdigest()[:8]
        fname = '%s-%s.%s' % (slug, h, ext)
        dest = os.path.join(DEST, fname)
        shutil.move(tmp, dest)
        # resize if >500KB or wider than 1000px
        im2 = Image.open(dest)
        if os.path.getsize(dest) > 500 * 1024 or im2.width > 1000:
            im2.thumbnail((800, 800))
            if ext == 'png' and im2.mode in ('RGBA', 'LA', 'P'):
                pass  # keep png; convert below if still big
            im2.save(dest, quality=82, optimize=True)
            if os.path.getsize(dest) > 500 * 1024 and ext == 'png':
                jpg = dest[:-4] + '.jpg'
                im2.convert('RGB').save(jpg, quality=82, optimize=True)
                os.remove(dest)
                dest = jpg
                fname = os.path.basename(jpg)
        im3 = Image.open(dest)
        print('OK %s %dx%d %d bytes' % (fname, im3.width, im3.height, os.path.getsize(dest)))
        return 0
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)

if __name__ == '__main__':
    sys.exit(main())

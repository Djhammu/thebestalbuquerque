#!/usr/bin/env python3
"""Upload thebestalbuquerque.com photo library to the R2 bucket.

Run ONLY after R2 has been enabled on the Cloudflare account
(dashboard: R2 -> "Add R2 subscription to my account") and the bucket
`thebestalbuquerque-images` plus a bucket-scoped R2 API token exist.

Credentials are read ONLY from environment variables (never from files):
  R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY
  R2_ACCOUNT_ID (default: fe29e36df6a7174f1145a17909b3f3e8)
  R2_BUCKET     (default: thebestalbuquerque-images)

Usage:
  R2_ACCESS_KEY_ID=... R2_SECRET_ACCESS_KEY=... python3 upload_images.py
"""
import os
import sys
import mimetypes
from concurrent.futures import ThreadPoolExecutor, as_completed

import boto3
from botocore.config import Config

SRC_DIR = "/home/hatch/workspace/thebestalbuquerque/public/assets/images"
FONTS_DIR = "/home/hatch/workspace/thebestalbuquerque/public/assets/fonts"
ACCOUNT_ID = os.environ.get("R2_ACCOUNT_ID", "fe29e36df6a7174f1145a17909b3f3e8")
BUCKET = os.environ.get("R2_BUCKET", "thebestalbuquerque-images")
ENDPOINT = f"https://{ACCOUNT_ID}.r2.cloudflarestorage.com"

# Explicit mapping; do not rely on the system mime database.
CONTENT_TYPES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".png": "image/png",    ".woff2": "font/woff2",
}

MAX_ATTEMPTS = 3
WORKERS = 8


def main():
    access_key = os.environ.get("R2_ACCESS_KEY_ID")
    secret_key = os.environ.get("R2_SECRET_ACCESS_KEY")
    if not access_key or not secret_key:
        print("ERROR: set R2_ACCESS_KEY_ID and R2_SECRET_ACCESS_KEY env vars", file=sys.stderr)
        sys.exit(1)

    s3 = boto3.client(
        "s3",
        endpoint_url=ENDPOINT,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name="auto",
        config=Config(retries={"max_attempts": 5, "mode": "standard"}),
    )

    jobs = []
    for fname in sorted(os.listdir(SRC_DIR)):
        path = os.path.join(SRC_DIR, fname)
        if os.path.isfile(path):
            jobs.append((path, fname))
    if os.path.isdir(FONTS_DIR):
        for fname in sorted(os.listdir(FONTS_DIR)):
            path = os.path.join(FONTS_DIR, fname)
            if os.path.isfile(path):
                jobs.append((path, "fonts/" + fname))
    total_bytes = sum(os.path.getsize(path) for path, _ in jobs)
    print(f"Uploading {len(jobs)} files ({total_bytes / 1024 / 1024:.1f} MB) to s3://{BUCKET}/")

    def upload_one(job):
        path, key = job
        ext = os.path.splitext(key)[1].lower()
        ctype = CONTENT_TYPES.get(ext, mimetypes.guess_type(key)[0] or "application/octet-stream")
        last_err = None
        for attempt in range(1, MAX_ATTEMPTS + 1):
            try:
                s3.upload_file(path, BUCKET, key, ExtraArgs={
                    "ContentType": ctype,
                    "CacheControl": "public, max-age=31536000, immutable",
                })
                return key, True, None
            except Exception as e:  # noqa: BLE001 - retry loop, report at end
                last_err = e
        return key, False, str(last_err)

    ok, failed = 0, []
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(upload_one, job): job for job in jobs}
        for fut in as_completed(futures):
            fname, success, err = fut.result()
            if success:
                ok += 1
            else:
                failed.append((fname, err))
            if (ok + len(failed)) % 25 == 0:
                print(f"  ... {ok + len(failed)}/{len(jobs)} done ({ok} ok, {len(failed)} failed)")

    print(f"RESULT: {ok}/{len(jobs)} uploaded, {len(failed)} failed, {total_bytes} bytes total")
    if failed:
        for fname, err in failed:
            print(f"  FAILED: {fname}: {err}")
        sys.exit(2)


if __name__ == "__main__":
    main()

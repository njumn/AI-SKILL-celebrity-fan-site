#!/usr/bin/env python3
"""匿名上传文件到 qu.ax，返回页面地址与直链。

用法：
    python upload_quax.py <zip 路径>

输出 JSON：
    {"url": "https://qu.ax/<id>", "direct": "https://qu.ax/x/<id>.zip", "size": ..., "expires": ...}

说明：qu.ax 直接下载地址固定为 https://qu.ax/x/<id>.zip（不是页面地址）；
GitHub Actions 里 curl 要带浏览器 UA 和 Referer（页面地址）。
"""
import argparse
import json
import mimetypes
import os
import sys
import urllib.request
import uuid

UPLOAD_URL = "https://qu.ax/upload.php"


def upload(path: str) -> dict:
    filename = os.path.basename(path)
    with open(path, "rb") as f:
        data = f.read()
    boundary = "----fansite" + uuid.uuid4().hex
    ctype = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    parts = [
        ("--%s\r\n" % boundary).encode(),
        ('Content-Disposition: form-data; name="files[]"; filename="%s"\r\n' % filename).encode("utf-8"),
        ("Content-Type: %s\r\n\r\n" % ctype).encode(),
        data,
        ("\r\n--%s--\r\n" % boundary).encode(),
    ]
    body = b"".join(parts)
    req = urllib.request.Request(
        UPLOAD_URL,
        data=body,
        headers={
            "Content-Type": "multipart/form-data; boundary=" + boundary,
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            "Accept": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
    res = json.loads(raw)
    if not res.get("success") or not res.get("files"):
        raise RuntimeError("qu.ax upload failed: %s" % raw[:500])
    f = res["files"][0]
    page = f["url"].rstrip("/")
    fid = page.rsplit("/", 1)[-1]
    return {
        "url": page,
        "direct": "https://qu.ax/x/%s.zip" % fid,
        "size": f.get("size"),
        "expires": f.get("expires"),
        "file_name": f.get("file_name"),
    }


def main():
    ap = argparse.ArgumentParser(description="Upload a zip to qu.ax and print its links.")
    ap.add_argument("file", help="要上传的文件（zip）")
    args = ap.parse_args()
    if not os.path.isfile(args.file):
        sys.exit("[upload_quax] 文件不存在: %s" % args.file)
    print(json.dumps(upload(args.file), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""把「单文件 HTML + assets/」打成一个 zip，供 qu.ax 上传和 GitHub Actions 拉取。

zip 根目录结构（与 .github/workflows/publish.yml 对应）：
    <html 文件名>.html
    assets/...

用法：
    python pack_site.py <site.html> [--out <zip 路径>] [--assets-dir <素材目录>]
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

ASSET_RE = re.compile(r'assets/[A-Za-z0-9_\-./]+\.(?:jpg|jpeg|png|webp|gif|svg|mp3|mp4|woff2?)')


def main():
    ap = argparse.ArgumentParser(description="Package a fan-site HTML + assets/ into a zip.")
    ap.add_argument("html", help="站点 HTML 文件路径")
    ap.add_argument("--out", help="输出 zip 路径（默认：<html 同目录>/<html 名>-打包.zip）")
    ap.add_argument("--assets-dir", help="素材目录（默认：<html 同目录>/assets）")
    args = ap.parse_args()

    html = Path(args.html).resolve()
    if not html.is_file():
        sys.exit(f"[pack_site] HTML 不存在: {html}")

    root = html.parent
    assets_dir = Path(args.assets_dir).resolve() if args.assets_dir else root / "assets"
    files = sorted(p for p in assets_dir.rglob("*") if p.is_file()) if assets_dir.is_dir() else []
    if not files:
        print(f"[pack_site] 警告：素材目录为空或不存在: {assets_dir}", file=sys.stderr)

    # 检查 HTML 里以 assets/ 开头的静态引用是否都找得到（只扫描 src / url() 里的相对路径）
    text = html.read_text(encoding="utf-8", errors="ignore")
    refs = sorted(set(ASSET_RE.findall(text)))
    missing = [r for r in refs if not (root / r).is_file()]

    out = Path(args.out).resolve() if args.out else root / (html.stem + "-打包.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(html, html.name)
        for p in files:
            z.write(p, "assets/" + p.relative_to(assets_dir).as_posix())

    with zipfile.ZipFile(out) as z:
        entries = len(z.namelist())

    report = {
        "zip": str(out),
        "entries": entries,
        "assets": len(files),
        "bytes": out.stat().st_size,
        "referenced_assets": len(refs),
        "missing_refs": missing,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

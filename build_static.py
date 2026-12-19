"""Export the Novfensec Django site to a self-contained static directory (`dist/`).

Usage:
    python build_static.py
    python build_static.py --output dist --base-path /novfensec-web-dark
    SITE_URL=https://novfensec.vercel.app python build_static.py
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def _prefix_root_relative_urls(html: str, base_path: str) -> str:
    """Prefix root-relative paths (`/...`) for subpath hosting (e.g. GitHub Pages)."""
    if not base_path:
        return html
    bp = "/" + base_path.strip("/")

    def replace_attr(match: re.Pattern[str] | re.Match[str]) -> str:
        attr, quote, path = match.group(1), match.group(2), match.group(3)
        if path.startswith("//") or path.startswith(bp + "/") or path == bp:
            return match.group(0)
        return f"{attr}={quote}{bp}{path}{quote}"

    html = re.sub(r'(href|src|action)=(["\'])(/(?!/)[^"\']*)\2', replace_attr, html)
    html = html.replace('data-base-path=""', f'data-base-path="{bp}"')
    return html


def build(output_dir: Path, base_path: str = "") -> None:
    os.environ["DJANGO_SETTINGS_MODULE"] = "nfsWEB.settings"
    os.environ["STATIC_BUILD"] = "True"
    os.environ.setdefault("DJANGO_DEBUG", "False")

    sys.path.insert(0, str(BASE_DIR))

    import django

    django.setup()

    from django.conf import settings
    from django.test import Client

    from surface.data import POSTS

    # Force clean static storage for export
    settings.STATIC_BUILD = True
    settings.DEBUG = False
    settings.ALLOWED_HOSTS = ["*", "testserver"]

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    client = Client()

    routes: list[tuple[str, str]] = [
        ("/", "index.html"),
        ("/about/", "about/index.html"),
        ("/cv/", "cv/index.html"),
        ("/portfolio/", "portfolio/index.html"),
        ("/blog/", "blog/index.html"),
        ("/contact/", "contact/index.html"),
        ("/sponsor/", "sponsor/index.html"),
        ("/privacy/", "privacy/index.html"),
        ("/terms/", "terms/index.html"),
        ("/robots.txt", "robots.txt"),
        ("/sitemap.xml", "sitemap.xml"),
    ]
    for post in POSTS:
        slug = post["slug"]
        routes.append((f"/blog/{slug}/", f"blog/{slug}/index.html"))

    for route, rel_target in routes:
        response = client.get(route, secure=True)
        if response.status_code != 200:
            raise RuntimeError(f"Expected 200 for {route}, got {response.status_code}")
        target = output_dir / rel_target
        target.parent.mkdir(parents=True, exist_ok=True)
        content = response.content.decode("utf-8")
        if rel_target.endswith(".html"):
            content = _prefix_root_relative_urls(content, base_path)
        target.write_text(content, encoding="utf-8")
        print(f"  rendered {route} -> {rel_target}")

    # Render custom 404.html
    err_response = client.get("/__static_404_check__/", secure=True)
    html_404 = _prefix_root_relative_urls(err_response.content.decode("utf-8"), base_path)
    (output_dir / "404.html").write_text(html_404, encoding="utf-8")
    print("  rendered 404 -> 404.html")

    # Copy static assets directly from surface/static into dist/static
    src_static = BASE_DIR / "surface" / "static"
    dst_static = output_dir / "static"
    shutil.copytree(src_static, dst_static)
    print(f"  copied static assets -> {dst_static.relative_to(output_dir)}")

    # Prevent GitHub Pages Jekyll from ignoring folders/files
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Done! Static site exported to: {output_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build static Novfensec site from Django templates.")
    parser.add_argument("--output", default="dist", help="Output directory (default: dist)")
    parser.add_argument(
        "--base-path",
        default=os.environ.get("BASE_PATH", ""),
        help="Optional subpath prefix, e.g. /novfensec-web-dark for GitHub Pages project sites",
    )
    args = parser.parse_args()
    build(Path(args.output).resolve(), base_path=args.base_path)


if __name__ == "__main__":
    main()

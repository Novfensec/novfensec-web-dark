from __future__ import annotations

import hashlib
from pathlib import Path

from django.conf import settings

from .data import SITE_META, SOCIAL_LINKS, build_search_index


def _asset_hash(rel_path: str) -> str:
    file_path = Path(settings.BASE_DIR) / "surface" / "static" / rel_path
    try:
        return hashlib.sha256(file_path.read_bytes()).hexdigest()[:10]
    except OSError:
        return "1"


def site_context(request):
    """Expose shared Novfensec brand metadata, social links, and search index."""
    footer_socials = [item for item in SOCIAL_LINKS if item["primary_footer"]]
    site_url = getattr(settings, "SITE_URL", SITE_META["site_url"]).rstrip("/")
    path = request.path if request else "/"
    if not path.startswith("/"):
        path = "/" + path
    canonical_url = f"{site_url}{path}"
    return {
        "site_meta": {**SITE_META, "site_url": site_url},
        "canonical_url": canonical_url,
        "css_version": _asset_hash("css/surface.css"),
        "js_version": _asset_hash("js/surface.js"),
        "social_links": SOCIAL_LINKS,
        "footer_socials": footer_socials,
        "search_index": build_search_index(),
        "static_build": getattr(settings, "STATIC_BUILD", False),
        "formspree_endpoint": getattr(settings, "FORMSPREE_ENDPOINT", ""),
        "current_year": SITE_META["current_year"],
    }

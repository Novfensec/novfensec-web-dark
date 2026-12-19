from __future__ import annotations

import json
from datetime import date
from xml.sax.saxutils import escape

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils.safestring import mark_safe

from .data import (
    CV_CERTIFICATIONS,
    CV_EDUCATION,
    CV_EXPERIENCE,
    CV_FEATURED_SLUGS,
    CV_KEY_SKILLS,
    CV_SUMMARY,
    FOCUS_AREAS,
    HERO_SLIDES,
    POSTS,
    PROJECT_CATEGORIES,
    PROJECTS,
    SITE_META,
    SKILL_GROUPS,
    SOCIAL_LINKS,
    SUPPORT_LINKS,
    TIMELINE,
)
from .models import Contact

ERROR_DETAILS = {
    "400": {
        "title": "Bad Request",
        "message": "The server could not understand that request. Check the link and try again.",
    },
    "403": {
        "title": "Access Denied",
        "message": "You do not have permission to view this page.",
    },
    "404": {
        "title": "Page Not Found",
        "message": "That route does not exist on Novfensec. It may have moved during the site refresh.",
    },
    "500": {
        "title": "Server Error",
        "message": "Something went wrong on our side. Please try again in a moment.",
    },
}


def _safe_redirect(request, fallback: str = "home"):
    referer = request.META.get("HTTP_REFERER")
    if referer and url_has_allowed_host_and_scheme(
        referer,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(referer)
    return redirect(fallback)


def _render_error(request, code: str, status: int):
    info = ERROR_DETAILS.get(code, ERROR_DETAILS["404"])
    context = {
        "error": code,
        "error_title": info["title"],
        "error_message": info["message"],
    }
    return render(request, "surface/error.html", context, status=status)


def surface(request):
    site_url = getattr(settings, "SITE_URL", SITE_META["site_url"]).rstrip("/")
    featured_projects = [project for project in PROJECTS if project["featured"]]
    structured_data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "name": SITE_META["owner"],
                "alternateName": SITE_META["brand"],
                "url": f"{site_url}/",
                "email": f"mailto:{SITE_META['email']}",
                "jobTitle": "Systems & Software Engineer",
                "sameAs": [item["url"] for item in SOCIAL_LINKS if item["slug"] != "discord"],
            },
            {
                "@type": "WebSite",
                "name": SITE_META["brand"],
                "url": f"{site_url}/",
                "description": SITE_META["default_description"],
            },
        ],
    }
    json_ld = mark_safe(json.dumps(structured_data).replace("</", "<\\/"))
    context = {
        "hero_slides": HERO_SLIDES,
        "focus_areas": FOCUS_AREAS,
        "featured_projects": featured_projects,
        "latest_posts": POSTS[:3],
        "structured_data_json": json_ld,
    }
    return render(request, "surface/startup.html", context)


def about(request):
    context = {
        "skill_groups": SKILL_GROUPS,
        "timeline": TIMELINE,
        "support_links": SUPPORT_LINKS,
        "focus_areas": FOCUS_AREAS,
    }
    return render(request, "surface/about.html", context)


def portfolio(request):
    selected = request.GET.get("category", "all").strip().lower()
    valid_slugs = {cat["slug"] for cat in PROJECT_CATEGORIES}
    if selected not in valid_slugs:
        selected = "all"
    context = {
        "projects": PROJECTS,
        "categories": PROJECT_CATEGORIES,
        "selected_category": selected,
        "support_links": SUPPORT_LINKS,
    }
    return render(request, "surface/portfolio.html", context)


def blog(request):
    context = {"posts": POSTS}
    return render(request, "surface/blog.html", context)


def blog_post(request, slug: str):
    post = next((item for item in POSTS if item["slug"] == slug), None)
    if not post:
        return _render_error(request, "404", status=404)
    return render(request, "surface/blog_post.html", {"post": post})


def cv(request):
    project_map = {project["slug"]: project for project in PROJECTS}
    selected_projects = [project_map[slug] for slug in CV_FEATURED_SLUGS if slug in project_map]
    other_projects = [project for project in PROJECTS if project["slug"] not in CV_FEATURED_SLUGS]
    context = {
        "cv_summary": CV_SUMMARY,
        "cv_key_skills": CV_KEY_SKILLS,
        "cv_experience": CV_EXPERIENCE,
        "cv_certifications": CV_CERTIFICATIONS,
        "cv_education": CV_EDUCATION,
        "selected_projects": selected_projects,
        "other_projects": other_projects,
        "posts": POSTS,
    }
    return render(request, "surface/cv.html", context)


def sponsor(request):
    return render(request, "surface/sponsor.html", {"support_links": SUPPORT_LINKS})


def github_sponsors(request):
    return redirect(SITE_META["sponsors_url"])


def paypal(request):
    return redirect(SITE_META["paypal_url"])


def privacy(request):
    return render(request, "surface/legal.html", {"doc": "privacy"})


def terms(request):
    return render(request, "surface/legal.html", {"doc": "terms"})


def robots(request):
    site_url = getattr(settings, "SITE_URL", SITE_META["site_url"]).rstrip("/")
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /login/",
        "Disallow: /signup/",
        "Disallow: /logout/",
        "",
        f"Sitemap: {site_url}/sitemap.xml",
        "",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def sitemap(request):
    site_url = getattr(settings, "SITE_URL", SITE_META["site_url"]).rstrip("/")
    today = date.today().isoformat()
    entries = [
        ("/", today),
        ("/portfolio/", today),
        ("/about/", today),
        ("/cv/", today),
        ("/blog/", today),
        ("/contact/", today),
        ("/sponsor/", today),
        ("/privacy/", today),
        ("/terms/", today),
        *[(f"/blog/{post['slug']}/", post["date"]) for post in POSTS],
    ]
    urls_xml = "\n".join(
        f"  <url>\n    <loc>{escape(site_url + path)}</loc>\n    <lastmod>{escape(lastmod)}</lastmod>\n  </url>"
        for path, lastmod in entries
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls_xml}\n"
        "</urlset>\n"
    )
    return HttpResponse(xml, content_type="application/xml; charset=utf-8")


def sitemap_index_redirect(request):
    return redirect("/sitemap.xml", permanent=True)


def github(request):
    return redirect(SITE_META["github_url"])


def codepen(request):
    return redirect(SITE_META["codepen_url"])


def channel(request):
    return redirect(SITE_META["youtube_sub_url"])


def stackoverflow(request):
    return redirect(SITE_META["stackoverflow_url"])


def linkedin(request):
    return redirect(SITE_META["linkedin_url"])


def pypi(request):
    return redirect(SITE_META["pypi_url"])


def reddit(request):
    return redirect(SITE_META["reddit_url"])


def discord(request):
    return redirect(SITE_META["discord_url"])


def contact(request):
    form_data = {"name": "", "email": "", "phone": "", "message": ""}
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        message = request.POST.get("message", "").strip()
        form_data = {"name": name, "email": email, "phone": phone, "message": message}

        if not name or not email or not message:
            messages.error(request, "Please fill in your name, email address, and message.")
        elif len(name) > 70 or len(phone) > 70:
            messages.error(request, "Name and phone fields must be 70 characters or fewer.")
        else:
            try:
                validate_email(email)
            except ValidationError:
                messages.error(request, "Please enter a valid email address.")
            else:
                Contact.objects.create(
                    name=name,
                    email=email,
                    phone=phone,
                    message=message,
                )
                messages.success(
                    request,
                    "Your message has been recorded. I'll get back to you soon.",
                )
                return redirect("contact")
    return render(request, "surface/contact.html", {"form_data": form_data})


def errora(request, exception):
    return _render_error(request, "404", status=404)


def errorb(request, exception):
    return _render_error(request, "400", status=400)


def errorc(request, exception):
    return _render_error(request, "403", status=403)


def errord(request, exception=None):
    return _render_error(request, "500", status=500)


def handlrSignUp(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        fname = request.POST.get("fname", "").strip()
        lname = request.POST.get("lname", "").strip()
        pass1 = request.POST.get("pass1", "")
        pass2 = request.POST.get("pass2", "")

        if len(username) < 3:
            messages.error(request, "Username must be at least 3 characters long.")
            return redirect("signup")

        if not username.isalnum():
            messages.error(request, "Username should only contain letters and numbers.")
            return redirect("signup")

        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Please enter a valid email address.")
            return redirect("signup")

        if pass1 != pass2:
            messages.error(request, "Passwords do not match.")
            return redirect("signup")

        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, "That username is already taken. Please choose another.")
            return redirect("signup")

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, "An account with that email already exists.")
            return redirect("signup")

        try:
            validate_password(pass1)
        except ValidationError as exc:
            for err in exc.messages:
                messages.error(request, err)
            return redirect("signup")

        myuser = User.objects.create_user(
            username=username,
            email=email,
            password=pass1,
            first_name=fname,
            last_name=lname,
        )
        login(request, myuser)
        messages.success(request, "Your account has been created. Welcome to Novfensec!")
        return redirect("home")

    return render(request, "surface/authenticate.html", {"signup": "current", "display": True})


def handlrLogin(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        loginusername = request.POST.get("loginusername", "").strip()
        loginpassword = request.POST.get("loginpassword", "")
        if not loginusername or not loginpassword:
            messages.error(request, "Please enter both username and password.")
            return redirect("login")

        user = authenticate(request, username=loginusername, password=loginpassword)
        if user is not None:
            login(request, user)
            messages.success(request, "Successfully logged in.")
            return redirect("home")

        messages.error(request, "Invalid credentials. Please try again.")
        return redirect("login")

    return render(request, "surface/authenticate.html", {"login": "current", "display": False})


def handlrLogout(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "Successfully logged out.")
    return _safe_redirect(request, fallback="home")

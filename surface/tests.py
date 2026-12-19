from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse

from .data import POSTS, PROJECTS
from .models import Contact


class SurfaceRoutesTests(TestCase):
    def test_public_pages_render_ok(self):
        routes = [
            reverse("home"),
            reverse("about"),
            reverse("cv"),
            reverse("resume"),
            reverse("portfolio"),
            reverse("blog"),
            reverse("contact"),
            reverse("sponsor"),
            reverse("privacy"),
            reverse("terms"),
            reverse("login"),
            reverse("signup"),
            reverse("robots"),
            reverse("sitemap"),
        ]
        for url in routes:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)

    def test_blog_posts_render_ok(self):
        for post in POSTS:
            response = self.client.get(reverse("blog_post", args=[post["slug"]]))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, post["title"])

    def test_portfolio_contains_real_projects(self):
        response = self.client.get(reverse("portfolio"))
        self.assertEqual(response.status_code, 200)
        for project in PROJECTS:
            self.assertContains(response, project["name"])

    def test_anchored_urls_return_404(self):
        for missing in ["/about-extra/", "/contact/extra/", "/blog/nonexistent-post/"]:
            with self.subTest(url=missing):
                response = self.client.get(missing)
                self.assertEqual(response.status_code, 404)
                self.assertContains(response, "404", status_code=404)

    def test_social_redirects(self):
        for name in [
            "github",
            "codepen",
            "channel",
            "stackoverflow",
            "linkedin",
            "pypi",
            "reddit",
            "discord",
            "github_sponsors",
            "paypal",
        ]:
            with self.subTest(route=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 302)
                self.assertTrue(response["Location"].startswith("https://"))

    def test_sponsor_page_has_github_and_paypal(self):
        response = self.client.get(reverse("sponsor"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "https://github.com/sponsors/novfensec")
        self.assertContains(response, "https://paypal.me/KARTAVYASHUKLA")
        self.assertContains(response, "data-toggle-support-banner")
        self.assertNotContains(response, 'id="nfsSupportBanner"')
        home = self.client.get(reverse("home"))
        self.assertContains(home, 'id="nfsSupportBanner"')
        self.assertContains(home, "data-dismiss-support")
        self.assertContains(home, 'id="nfsThemeToggle"')
        self.assertContains(home, "nfs_theme")
        self.assertEqual(self.client.get(reverse("support")).status_code, 200)
        self.assertEqual(self.client.get(reverse("donate")).status_code, 200)

    def test_seo_robots_sitemap_canonical_and_jsonld(self):
        robots_resp = self.client.get(reverse("robots"))
        self.assertContains(robots_resp, "Disallow: /admin/")
        self.assertContains(robots_resp, "Sitemap: https://novfensec.vercel.app/sitemap.xml")

        sitemap_resp = self.client.get(reverse("sitemap"))
        self.assertContains(sitemap_resp, "<lastmod>")
        self.assertContains(sitemap_resp, "/sponsor/</loc>")

        self.assertRedirects(
            self.client.get(reverse("sitemap_index")),
            "/sitemap.xml",
            status_code=301,
            fetch_redirect_response=False,
        )

        home = self.client.get(reverse("home"))
        self.assertContains(home, '<link rel="canonical" href="https://novfensec.vercel.app/">')
        self.assertContains(home, 'application/ld+json')
        self.assertContains(home, 'name="robots" content="index, follow"')
        self.assertContains(home, "https://novfensec-legacy.vercel.app")
        self.assertContains(home, "surface.css?v=")
        self.assertContains(home, "surface.js?v=")

        not_found = self.client.get("/does-not-exist/")
        self.assertContains(not_found, 'name="robots" content="noindex, nofollow"', status_code=404)

        login_page = self.client.get(reverse("login"))
        self.assertContains(login_page, 'name="robots" content="noindex, nofollow"')

    def test_cv_page_renders_details_without_private_phone(self):
        response = self.client.get(reverse("cv"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Awfer Tech Ltd.")
        self.assertContains(response, "Amity University Lucknow")
        self.assertContains(response, "CS50x")
        self.assertContains(response, "data-print-cv")
        self.assertNotContains(response, "9336250701")
        self.assertNotContains(response, "MS Office Suite")
        self.assertNotContains(response, "Saint James")
        self.assertNotContains(response, 'id="nfsSupportBanner"')

    def test_contact_submission_persists(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "Ada Lovelace",
                "email": "ada@example.com",
                "phone": "",
                "message": "Love the nth bootloader!",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Contact.objects.count(), 1)
        contact = Contact.objects.first()
        self.assertEqual(contact.name, "Ada Lovelace")

    def test_contact_rejects_invalid_email(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "Test",
                "email": "not-an-email",
                "message": "Hello",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Contact.objects.count(), 0)
        self.assertContains(response, "valid email")

    def test_auth_signup_login_logout(self):
        resp = self.client.post(
            reverse("signup"),
            {
                "username": "ab",
                "email": "a@example.com",
                "fname": "A",
                "lname": "B",
                "pass1": "StrongPass123!",
                "pass2": "StrongPass123!",
            },
            follow=True,
        )
        self.assertContains(resp, "at least 3 characters")

        resp = self.client.post(
            reverse("signup"),
            {
                "username": "novdev",
                "email": "novdev@example.com",
                "fname": "Nov",
                "lname": "Dev",
                "pass1": "StrongPass123!",
                "pass2": "StrongPass123!",
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(User.objects.filter(username="novdev").exists())

        logout_resp = self.client.post(reverse("logout"), follow=True)
        self.assertEqual(logout_resp.status_code, 200)

        login_resp = self.client.post(
            reverse("login"),
            {"loginusername": "novdev", "loginpassword": "wrong"},
            follow=True,
        )
        self.assertContains(login_resp, "Invalid credentials")

    @override_settings(STATIC_BUILD=True)
    def test_static_build_mode_hides_auth_and_sets_mailto(self):
        home = self.client.get(reverse("home"))
        self.assertNotContains(home, reverse("signup"))
        contact = self.client.get(reverse("contact"))
        self.assertContains(contact, 'data-static-mode="true"')

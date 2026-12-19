from __future__ import annotations

from datetime import datetime

CURRENT_YEAR = datetime.now().year

SITE_META = {
    "brand": "Novfensec",
    "brand_legal": "Novfensec Inc.",
    "owner": "Kartavya Shukla",
    "location": "Hardoi, Uttar Pradesh, India",
    "tagline": "Systems & Software Engineer | Open-Source Maintainer",
    "email": "novfensec@protonmail.com",
    "github_url": "https://github.com/Novfensec",
    "youtube_url": "https://www.youtube.com/@NovfensecInc",
    "youtube_sub_url": "https://www.youtube.com/@NovfensecInc?sub_confirmation=1",
    "linkedin_url": "https://www.linkedin.com/in/kartavya-shukla",
    "pypi_url": "https://pypi.org/user/Novfensec/",
    "codepen_url": "https://www.codepen.io/novfensec",
    "stackoverflow_url": "https://stackoverflow.com/users/16486510/novfensec",
    "discord_url": "https://discord.com/invite/SYt8gZVtzQ/",
    "reddit_url": "https://www.reddit.com/user/novfensec/",
    "sponsors_url": "https://github.com/sponsors/novfensec",
    "paypal_url": "https://paypal.me/KARTAVYASHUKLA",
    "opencollective_url": "https://opencollective.com/KvDeveloper",
    "site_url": "https://novfensec.vercel.app",
    "legacy_site_url": "https://novfensec-legacy.vercel.app",
    "orig_repo_url": "https://github.com/Novfensec/novfensec-web",
    "dark_repo_url": "https://github.com/Novfensec/novfensec-web-dark",
    "google_site_verification": "BVeOMOIR5PYCZt885TNx6W2DF5x9vgeJ8qGTI9oFoG0",
    "founded_year": 2020,
    "current_year": CURRENT_YEAR,
    "default_description": (
        "Portfolio of Kartavya Shukla (Novfensec). Systems programming, "
        "UEFI bootloaders, C++/Python native bindings, and cross-platform UI tooling."
    ),
    "default_keywords": (
        "Novfensec, Kartavya Shukla, systems programming, UEFI bootloader, nth, "
        "ksproject, Android build toolchain, pybindcef, VideoNative, CarbonKivy, "
        "KvDeveloper, Python, C++, x86 Intel Syntax Assembly"
    ),
}

HERO_SLIDES = [
    {
        "id": "systems",
        "image": "surface/img/surfaceC.jpg",
        "alt": "Dark minimalist engineering workstation representing systems programming",
        "eyebrow": "Systems & Firmware",
        "title": "UEFI Bootloaders & Low-Level Tooling",
        "description": (
            "Writing the nth boot protocol and graphical UEFI boot manager in C "
            "for 64-bit ELF and Linux EFI stub kernels."
        ),
        "cta_label": "View Systems Work",
        "cta_filter": "systems",
    },
    {
        "id": "native",
        "image": "surface/img/surfaceB.jpg",
        "alt": "Dual-screen coding setup representing native C++ and Python extensions",
        "eyebrow": "Native Bridges",
        "title": "C++ Performance with Python Simplicity",
        "description": (
            "Native extensions like pybindcef and VideoNative for embedded Chromium "
            "rendering and hardware-accelerated media decoding."
        ),
        "cta_label": "Explore Native Tools",
        "cta_filter": "native",
    },
    {
        "id": "ui",
        "image": "surface/img/nfs.jpg",
        "alt": "Dimly lit laptop representing cross-platform UI frameworks and browsers",
        "eyebrow": "Cross-Platform Toolchains & UI",
        "title": "ksproject, CarbonKivy & NfsBrowser",
        "description": (
            "Kivy project manager with an Android AGP build toolchain (Windows toolchain "
            "in progress), CarbonKivy UI components, and Python-native browsers."
        ),
        "cta_label": "Browse Toolchains & UI",
        "cta_filter": "ui",
    },
]

FOCUS_AREAS = [
    {
        "icon": "cpu",
        "title": "Systems & Bootloaders",
        "subtitle": "C · UEFI · x86 Assembly",
        "description": (
            "Low-level architecture, custom boot protocols, kernel interfaces, "
            "and lean C implementations close to the hardware."
        ),
        "href": "/portfolio/?category=systems",
    },
    {
        "icon": "layers",
        "title": "Native C++ / Python Bridges",
        "subtitle": "C++ · FFmpeg · CEF · PyBind",
        "description": (
            "High-throughput native extensions that eliminate Python bottlenecks "
            "in browser embedding, multimedia decoding, and ML math."
        ),
        "href": "/portfolio/?category=native",
    },
    {
        "icon": "layout",
        "title": "UI Frameworks & Build Toolchains",
        "subtitle": "Kivy · ksproject · Android AGP · Django",
        "description": (
            "Accessible component systems, full Android (and upcoming Windows) build "
            "toolchains via ksproject, GPU-accelerated webviews, and Django web apps."
        ),
        "href": "/portfolio/?category=packages",
    },
]

PROJECT_CATEGORIES = [
    {"slug": "all", "label": "All Projects"},
    {"slug": "systems", "label": "Systems & C"},
    {"slug": "native", "label": "Python & C++"},
    {"slug": "ui", "label": "UI & Apps"},
    {"slug": "packages", "label": "Packages"},
    {"slug": "classics", "label": "Classics"},
]

PROJECTS = [
    {
        "slug": "nth",
        "name": "nth",
        "category": "systems",
        "category_label": "Systems & C",
        "featured": True,
        "icon": "terminal",
        "tagline": "UEFI Bootloader & Protocol Reference",
        "description": (
            "Open-source UEFI bootloader written in C and reference implementation for "
            "the nth boot protocol. Includes a graphical boot manager that boots "
            "64-bit ELF kernels and standard Linux EFI stub kernels."
        ),
        "stack": ["C", "UEFI", "ELF64", "Linux EFI Stub"],
        "repo_url": "https://github.com/Novfensec/nth",
        "package_url": None,
        "package_label": None,
    },
    {
        "slug": "ksproject",
        "name": "ksproject",
        "category": "packages",
        "category_label": "Build Toolchain",
        "status": "Windows toolchain in dev",
        "featured": True,
        "icon": "layers",
        "tagline": "Full Android & Windows Build Toolchain",
        "description": (
            "Kivy project manager for cross-platform Python apps (Android, iOS, Windows, "
            "Linux, macOS). Core developer managing the Android, Windows, and Linux build "
            "toolchains and sister projects, packaging Android apps as pure AGP projects."
        ),
        "stack": ["Python", "Android AGP", "Gradle", "Windows", "Linux"],
        "repo_url": "https://github.com/kivy-school/ksproject",
        "package_url": None,
        "package_label": None,
    },
    {
        "slug": "pybindcef",
        "name": "pybindcef",
        "category": "native",
        "category_label": "Python & C++",
        "featured": True,
        "icon": "globe",
        "tagline": "High-Performance Python Bindings for CEF",
        "description": (
            "Native C++ Python bindings for the Chromium Embedded Framework (CEF) built "
            "with pybind11. Embed Chromium-based browsers directly inside Python apps."
        ),
        "stack": ["C++", "pybind11", "Python", "CEF"],
        "repo_url": "https://github.com/Novfensec/pybindcef",
        "package_url": "https://pypi.org/project/pybindcef/",
        "package_label": "PyPI",
    },
    {
        "slug": "videonative",
        "name": "VideoNative",
        "category": "native",
        "category_label": "Python & C++",
        "featured": True,
        "icon": "play",
        "tagline": "Low-Level Python Media Extension",
        "description": (
            "Lightweight C++ and Python extension for hardware-accelerated video and "
            "audio decoding using FFmpeg and miniaudio, avoiding standard Python "
            "media library bottlenecks."
        ),
        "stack": ["C++", "Python", "FFmpeg", "miniaudio"],
        "repo_url": "https://github.com/Novfensec/VideoNative",
        "package_url": None,
        "package_label": None,
    },
    {
        "slug": "carbonkivy",
        "name": "CarbonKivy",
        "category": "ui",
        "category_label": "UI & Apps",
        "featured": True,
        "icon": "grid",
        "tagline": "IBM Carbon Design System for Kivy",
        "description": (
            "UI library porting IBM Carbon Design System components and styling "
            "to Python's cross-platform Kivy framework."
        ),
        "stack": ["Python", "Kivy", "Kvlang", "Design System"],
        "repo_url": "https://github.com/CarbonKivy/CarbonKivy",
        "package_url": "https://pypi.org/project/carbonkivy/",
        "package_label": "PyPI",
    },
    {
        "slug": "kvdeveloper",
        "name": "KvDeveloper",
        "category": "packages",
        "category_label": "Packages",
        "featured": False,
        "icon": "zap",
        "tagline": "CLI scaffolding for Kivy apps",
        "description": (
            "CLI tool inspired by Expo CLI for React Native. Scaffolds Kivy apps "
            "with MVC templates and CarbonKivy/KivyMD setup."
        ),
        "stack": ["Python", "CLI", "Kivy", "MVC"],
        "repo_url": "https://github.com/Novfensec/KvDeveloper",
        "package_url": "https://pypi.org/project/kvdeveloper/",
        "package_label": "PyPI",
    },
    {
        "slug": "nfsbrowser-desktop",
        "name": "NfsBrowser-Desktop",
        "category": "ui",
        "category_label": "UI & Apps",
        "featured": True,
        "icon": "compass",
        "tagline": "Python-Native Desktop Web Browser",
        "description": (
            "Desktop web browser built in Python using pybindcef for the Chromium "
            "engine and CarbonKivy for the UI. Real-world testbed for both libraries."
        ),
        "stack": ["Python", "pybindcef", "CarbonKivy"],
        "repo_url": "https://github.com/Novfensec/NfsBrowser-Desktop",
        "package_url": None,
        "package_label": None,
    },
    {
        "slug": "coremlmath",
        "name": "coremlmath",
        "category": "native",
        "category_label": "Python & C++",
        "featured": False,
        "icon": "cpu",
        "tagline": "Multithreaded C++ ML math backend",
        "description": (
            "Python package backed by a multithreaded C++ core designed for "
            "high-performance numerical and machine-learning math operations."
        ),
        "stack": ["C++", "Python", "Multithreading", "ML"],
        "repo_url": "https://github.com/Novfensec/coremlmath",
        "package_url": "https://pypi.org/project/coremlmath/",
        "package_label": "PyPI",
    },
    {
        "slug": "nfswebview",
        "name": "NfsWebview",
        "category": "ui",
        "category_label": "UI & Apps",
        "featured": False,
        "icon": "smartphone",
        "tagline": "GPU-to-GPU Android WebView for Kivy",
        "description": (
            "Hardware-accelerated Android WebView rendering layer engineered for "
            "smooth integration inside Kivy apps, powering mobile NfsBrowser builds."
        ),
        "stack": ["Python", "Android", "Kivy", "GPU"],
        "repo_url": "https://github.com/novfensec/nfswebview",
        "package_url": "https://pypi.org/project/nfswebview/",
        "package_label": "PyPI",
    },
    {
        "slug": "nfsbrowser",
        "name": "NfsBrowser",
        "category": "ui",
        "category_label": "UI & Apps",
        "featured": False,
        "icon": "globe",
        "tagline": "Cross-platform browser built in Python",
        "description": (
            "Cross-platform Python browser project combining custom webview rendering "
            "layers with clean, modern navigation UI components."
        ),
        "stack": ["Python", "Kivy", "NfsWebview"],
        "repo_url": "https://github.com/Novfensec/NfsBrowser",
        "package_url": None,
        "package_label": None,
    },
    {
        "slug": "tkmodule",
        "name": "tkmodule",
        "category": "packages",
        "category_label": "Packages",
        "featured": False,
        "icon": "box",
        "tagline": "Pythonic helpers for Tkinter GUIs",
        "description": (
            "Utility and widget package published on PyPI that equips developers "
            "with streamlined, more Pythonic abstractions for building Tkinter apps."
        ),
        "stack": ["Python", "Tkinter", "GUI"],
        "repo_url": "https://github.com/Novfensec/tkmodule",
        "package_url": "https://pypi.org/project/tkmodule/",
        "package_label": "PyPI",
    },
    {
        "slug": "pypresplash",
        "name": "pypresplash",
        "category": "packages",
        "category_label": "Packages",
        "featured": False,
        "icon": "zap",
        "tagline": "Cross-platform animated splash screens",
        "description": (
            "Cross-platform Python splash screen module with smooth animations "
            "and transparency support, published on PyPI."
        ),
        "stack": ["Python", "Cross-Platform", "GUI"],
        "repo_url": "https://github.com/novfensec/pypresplash",
        "package_url": "https://pypi.org/project/pypresplash/",
        "package_label": "PyPI",
    },
    {
        "slug": "tkmodule-notepad",
        "name": "Notepad with TkModule",
        "category": "classics",
        "category_label": "Classics",
        "featured": False,
        "icon": "terminal",
        "tagline": "Desktop text editor built with TkModule",
        "description": (
            "Classic Python desktop Notepad built during the early Novfensec series, "
            "complete with file dialogs, menubar bindings, and a companion ASMR video."
        ),
        "stack": ["Python", "Tkinter", "tkmodule"],
        "repo_url": "https://github.com/Novfensec/Notepad-using-tkinter-and-tkmodule",
        "package_url": "https://youtu.be/s_TFEMCpVE0",
        "package_label": "Watch Video",
    },
    {
        "slug": "advanced-js-tic-tac-toe",
        "name": "Advanced JS Tic Tac Toe",
        "category": "classics",
        "category_label": "Classics",
        "featured": False,
        "icon": "gamepad",
        "tagline": "Playable browser game from the 2020 archive",
        "description": (
            "Tic Tac Toe web app from the original novfensec-web site, built with "
            "vanilla JavaScript and hosted on GitHub Pages."
        ),
        "stack": ["JavaScript", "HTML5", "CSS3"],
        "repo_url": "https://github.com/Novfensec/Advanced-JS-Tic-Tac-Toe",
        "package_url": "https://novfensec.github.io/Advanced-JS-Tic-Tac-Toe/",
        "package_label": "Play Live",
    },
]

POSTS = [
    {
        "slug": "building-a-notepad-application-with-tkmodule-a-pythonic-approach",
        "title": "Building a Notepad Application with TkModule: A Pythonic Approach",
        "author": "Kartavya Shukla",
        "date": "2022-03-24",
        "date_display": "March 24, 2022",
        "read_time": "5 min read",
        "tags": ["Python", "Tkinter", "TkModule", "GUI", "Project"],
        "excerpt": (
            "Tkinter is Python's standard GUI library, yet its boilerplate can slow "
            "you down. Here is a step-by-step walkthrough of building a full Notepad "
            "desktop application with TkModule."
        ),
        "repo_url": "https://github.com/Novfensec/Notepad-using-tkinter-and-tkmodule",
        "video_url": "https://youtu.be/s_TFEMCpVE0",
        "template": "surface/posts/tkmodule_notepad.html",
    },
]

SOCIAL_LINKS = [
    {
        "slug": "github",
        "name": "GitHub",
        "handle": "@Novfensec",
        "description": "Open-source repositories, bootloaders, C++ bindings, and tools.",
        "url": SITE_META["github_url"],
        "route": "github",
        "primary_footer": True,
    },
    {
        "slug": "youtube",
        "name": "YouTube",
        "handle": "@NovfensecInc",
        "description": "Programming tutorials, project walkthroughs, and devlogs.",
        "url": SITE_META["youtube_url"],
        "route": "channel",
        "primary_footer": True,
    },
    {
        "slug": "linkedin",
        "name": "LinkedIn",
        "handle": "in/kartavya-shukla",
        "description": "Professional profile, engineering updates, and collaborations.",
        "url": SITE_META["linkedin_url"],
        "route": "linkedin",
        "primary_footer": True,
    },
    {
        "slug": "pypi",
        "name": "PyPI",
        "handle": "user/Novfensec",
        "description": "Published Python packages including CarbonKivy, KvDeveloper & pybindcef.",
        "url": SITE_META["pypi_url"],
        "route": "pypi",
        "primary_footer": True,
    },
    {
        "slug": "stackoverflow",
        "name": "Stack Overflow",
        "handle": "novfensec",
        "description": "Community Q&A, debugging solutions, and Python/Kivy answers.",
        "url": SITE_META["stackoverflow_url"],
        "route": "stackoverflow",
        "primary_footer": True,
    },
    {
        "slug": "codepen",
        "name": "CodePen",
        "handle": "@novfensec",
        "description": "Front-end experiments, CSS layouts, and interactive UI snippets.",
        "url": SITE_META["codepen_url"],
        "route": "codepen",
        "primary_footer": False,
    },
    {
        "slug": "discord",
        "name": "Discord",
        "handle": "Novfensec Community",
        "description": "Hang out, ask questions, share builds, and discuss open source.",
        "url": SITE_META["discord_url"],
        "route": "discord",
        "primary_footer": True,
    },
    {
        "slug": "reddit",
        "name": "Reddit",
        "handle": "u/novfensec",
        "description": "Project demos, systems programming threads, and community posts.",
        "url": SITE_META["reddit_url"],
        "route": "reddit",
        "primary_footer": True,
    },
]

SUPPORT_LINKS = [
    {
        "slug": "github",
        "name": "GitHub Sponsors",
        "handle": "github.com/sponsors/novfensec",
        "description": "Monthly or one-time sponsorship directly on GitHub.",
        "url": SITE_META["sponsors_url"],
    },
    {
        "slug": "paypal",
        "name": "PayPal",
        "handle": "paypal.me/KARTAVYASHUKLA",
        "description": "One-time support directly via PayPal.me.",
        "url": SITE_META["paypal_url"],
    },
]

SKILL_GROUPS = [
    {
        "title": "Languages",
        "icon": "terminal",
        "items": ["C", "C++", "x86 Intel Syntax Assembly", "Python", "JavaScript", "Java"],
    },
    {
        "title": "Core Domains",
        "icon": "cpu",
        "items": ["Systems Programming", "Bootloaders", "Native Bindings (C++/Python)", "UI Frameworks", "Cross-Platform Architecture"],
    },
    {
        "title": "Toolchains & Build Systems",
        "icon": "layers",
        "items": ["ksproject", "Android Gradle Plugin (AGP)", "Windows Toolchain (WIP)", "UEFI / ELF64", "Linux EFI Stub", "Git & CI/CD"],
    },
    {
        "title": "Frameworks & Native Libraries",
        "icon": "layout",
        "items": ["CEF (Chromium)", "FFmpeg", "miniaudio", "Kivy & Kvlang", "Carbon Design System", "Django"],
    },
]

TIMELINE = [
    {
        "year": "2020",
        "title": "Novfensec Begins",
        "description": (
            "Started building the Novfensec brand and this very Django site while "
            "learning full-stack web development, Python, and sharing tutorials on YouTube."
        ),
    },
    {
        "year": "2021-2022",
        "title": "Developer Tooling & GUI Packages",
        "description": (
            "Built Python desktop/mobile GUI utilities, published tkmodule on PyPI, "
            "and posted answers on Stack Overflow and Discord."
        ),
    },
    {
        "year": "2023-2024",
        "title": "Cross-Platform Ecosystem",
        "description": (
            "Built KvDeveloper for Kivy project scaffolding and started porting "
            "IBM Carbon Design components to Kivy with CarbonKivy."
        ),
    },
    {
        "year": "2025",
        "title": "Native C++ / Python Bridges",
        "description": (
            "Focused on native extensions: pybindcef for embedded Chromium, VideoNative "
            "with FFmpeg and miniaudio, coremlmath, NfsWebview, and NfsBrowser-Desktop."
        ),
    },
    {
        "year": "2026",
        "title": "Systems, Toolchains & Site Update",
        "description": (
            "Working on the nth UEFI bootloader in C, Android and Windows build toolchains "
            "in ksproject, and finishing the dark-mode Django rewrite of Novfensec."
        ),
    },
]


CV_EXPERIENCE = [
    {
        "role": "Software Engineer & Product Designer",
        "company": "Awfer Tech Ltd.",
        "period": "Nov 2025 - Present",
        "bullets": [
            (
                "Engineered the Awfer Control Board desktop application across Windows, "
                "Linux, and macOS with an authenticated admin interface enabling verified "
                "operators to manage and monitor drivers."
            ),
            (
                "Designed and implemented the cross-platform driver application in Python "
                "using CarbonKivy, building reusable UI components for operator workflows."
            ),
        ],
    },
]

CV_KEY_SKILLS = [
    {
        "label": "Languages",
        "items": ["C", "C++", "Python", "x86 Assembly (Intel syntax)", "Java", "JavaScript"],
    },
    {
        "label": "Systems & Frameworks",
        "items": [
            "UEFI",
            "CEF (Chromium Embedded Framework)",
            "pybind11",
            "FFmpeg",
            "miniaudio",
            "Kivy",
            "Django",
            "Android Gradle Plugin (AGP)",
        ],
    },
    {
        "label": "Tools & Toolchains",
        "items": ["Git", "CMake", "MSVC", "GCC", "NASM", "QEMU", "Android SDK Build Tools", "Gradle"],
    },
    {
        "label": "Core Areas",
        "items": [
            "Data Structures & Algorithms",
            "System Design",
            "C++/Python Native Bindings",
            "Cross-Platform Architecture (Windows, Linux, macOS, Android)",
            "UI/UX & Web Development",
        ],
    },
]

CV_PROJECTS = [
    {
        "name": "pybindcef",
        "stack": "C++, pybind11, Python, CEF",
        "summary": (
            "Developed native C++ Python bindings for the Chromium Embedded Framework "
            "using pybind11, enabling embedded multi-tab Chromium browsers inside Python apps."
        ),
        "link_label": "github.com/Novfensec/pybindcef",
        "link_url": "https://github.com/Novfensec/pybindcef",
    },
    {
        "name": "ksproject",
        "stack": "Python, Android AGP, Gradle, Windows, Linux",
        "summary": (
            "Core maintainer of a cross-platform Python app build toolchain (Android, iOS, "
            "Windows, Linux, macOS). Built the pure Android Gradle Plugin (AGP) packaging "
            "pipeline and lead Windows/Linux toolchain development and sister projects."
        ),
        "link_label": "github.com/kivy-school/ksproject",
        "link_url": "https://github.com/kivy-school/ksproject",
    },
    {
        "name": "VideoNative",
        "stack": "C++, Python, FFmpeg, miniaudio",
        "summary": (
            "Built a lightweight C++ Python extension for hardware-accelerated video and "
            "audio decoding, bypassing bottlenecks in pure-Python media libraries."
        ),
        "link_label": "github.com/Novfensec/VideoNative",
        "link_url": "https://github.com/Novfensec/VideoNative",
    },
    {
        "name": "CarbonKivy",
        "stack": "Python, Kivy, Kvlang",
        "summary": (
            "Created and published an open-source UI library porting IBM Carbon Design "
            "System components to Python's cross-platform Kivy framework."
        ),
        "link_label": "github.com/CarbonKivy/CarbonKivy",
        "link_url": "https://github.com/CarbonKivy/CarbonKivy",
    },
    {
        "name": "NfsBrowser (Desktop & Android)",
        "stack": "Python, pybindcef, CarbonKivy, NfsWebview",
        "summary": (
            "Built multi-tab web browsers in Python for Desktop and Android, combining "
            "pybindcef, NfsWebview, and CarbonKivy into end-to-end applications."
        ),
        "link_label": "github.com/Novfensec/NfsBrowser-Desktop",
        "link_url": "https://github.com/Novfensec/NfsBrowser-Desktop",
    },
    {
        "name": "nth",
        "stack": "C, UEFI, ELF64",
        "summary": (
            "Authored an open-source UEFI bootloader and reference implementation for "
            "the nth boot protocol with a graphical boot manager for 64-bit ELF and "
            "Linux EFI stub kernels."
        ),
        "link_label": "github.com/Novfensec/nth",
        "link_url": "https://github.com/Novfensec/nth",
    },
]

CV_CERTIFICATIONS = [
    {
        "title": "CS50x: Introduction to Computer Science",
        "issuer": "Harvard University",
        "date": "Dec 2025",
        "url": "https://cs50.harvard.edu/certificates/6322bb8e-da26-49ad-9e8c-112c81d8a2a8",
    },
]

CV_EDUCATION = [
    {
        "degree": "Bachelor of Technology (B.Tech) in Computer Science and Engineering",
        "institution": "Amity University Lucknow, Uttar Pradesh, India",
        "period": "Expected Jun 2029",
        "score": "CGPA: 9.46 / 10.0 (Year 1)",
    },
]

CV_OTHER_PACKAGES = [
    {"name": "KvDeveloper", "note": "Kivy CLI scaffolding", "url": "https://pypi.org/project/kvdeveloper/"},
    {"name": "coremlmath", "note": "C++ multithreaded ML math", "url": "https://pypi.org/project/coremlmath/"},
    {"name": "pypresplash", "note": "cross-platform splash screens", "url": "https://pypi.org/project/pypresplash/"},
    {"name": "tkmodule", "note": "Tkinter helpers", "url": "https://pypi.org/project/tkmodule/"},
]

CV_FEATURED_SLUGS = [
    "pybindcef",
    "carbonkivy",
    "nfsbrowser-desktop",
    "ksproject",
    "videonative",
    "nth",
]

CV_SUMMARY = (
    "Systems and cross-platform software engineer building C, C++, and Python "
    "tooling since 2020. Experienced with native Python bindings (pybind11, CEF, "
    "FFmpeg), Android/Windows/Linux build toolchains, UI frameworks, and UEFI bootloaders."
)


def build_search_index() -> list[dict[str, str]]:
    """Return a compact JSON-serializable index powering instant client-side search."""
    items: list[dict[str, str]] = [
        {
            "title": "Home",
            "kind": "Page",
            "description": "Hero showcase, focus areas, and featured Novfensec projects.",
            "url": "/",
            "keywords": "home novfensec kartavya start landing",
        },
        {
            "title": "CV / Resume",
            "kind": "Page",
            "description": "Printable CV for Kartavya Shukla covering competencies, projects, and timeline.",
            "url": "/cv/",
            "keywords": "cv resume pdf print skills experience kartavya shukla",
        },
        {
            "title": "Portfolio",
            "kind": "Page",
            "description": "Filterable showcase of projects, packages, and developer profiles.",
            "url": "/portfolio/",
            "keywords": "portfolio projects repos packages social links",
        },
        {
            "title": "About",
            "kind": "Page",
            "description": "The Novfensec story since 2020, skills stack, and engineering timeline.",
            "url": "/about/",
            "keywords": "about bio kartavya shukla skills stack timeline",
        },
        {
            "title": "Blog",
            "kind": "Page",
            "description": "Dev notes and archived tutorials from the original Novfensec site.",
            "url": "/blog/",
            "keywords": "blog articles notes tutorials writing tkmodule notepad",
        },
        {
            "title": "Contact",
            "kind": "Page",
            "description": "Send a message or reach out via novfensec@protonmail.com.",
            "url": "/contact/",
            "keywords": "contact email message hire collaborate protonmail",
        },
        {
            "title": "Legacy Site (2020)",
            "kind": "Archive",
            "description": "Original Novfensec Django site running at novfensec-legacy.vercel.app.",
            "url": SITE_META["legacy_site_url"],
            "external": "true",
            "keywords": "legacy archive old original 2020 novfensec-web novfensec-legacy",
        },
        {
            "title": "Support / Donate",
            "kind": "Page",
            "description": "Support the work on GitHub Sponsors or via PayPal.",
            "url": "/sponsor/",
            "keywords": "support donate sponsor github sponsors paypal kartavyashukla",
        },
    ]
    for post in POSTS:
        items.append(
            {
                "title": post["title"],
                "kind": "Article",
                "description": post["excerpt"],
                "url": f"/blog/{post['slug']}/",
                "keywords": " ".join([post["author"], *post["tags"], post["excerpt"]]).lower(),
            }
        )
    for project in PROJECTS:
        items.append(
            {
                "title": project["name"],
                "kind": project["category_label"],
                "description": project["tagline"],
                "url": project["repo_url"] or project["package_url"] or "/portfolio/",
                "external": "true",
                "keywords": " ".join([project["description"], *project["stack"]]).lower(),
            }
        )
    for social in SOCIAL_LINKS:
        items.append(
            {
                "title": f"{social['name']} ({social['handle']})",
                "kind": "Profile",
                "description": social["description"],
                "url": social["url"],
                "external": "true",
                "keywords": f"{social['slug']} {social['name']} {social['handle']} social".lower(),
            }
        )
    for group in SKILL_GROUPS:
        items.append(
            {
                "title": group["title"],
                "kind": "Skills",
                "description": ", ".join(group["items"]),
                "url": "/about/#skills",
                "keywords": " ".join(group["items"]).lower(),
            }
        )
    return items

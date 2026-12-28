"""The words of the three CVs. Shared facts are written once, so they cannot disagree.
Every claim must be in the qa-engineering-portfolio CV_FACTS.md, in a product's own repository, or on the main CV.
**bold** and [text](address) are the only marks used."""
NAME = "Joshua Bankole"
PLACE = "Abuja, Nigeria · Open to remote work or relocation"
CONTACT = "+234 816 532 0780 · [j0shbankole19@gmail.com](mailto:j0shbankole19@gmail.com) · [linkedin.com/in/joshua-bankole-218600249](https://www.linkedin.com/in/joshua-bankole-218600249)"
SITE = "[joshuabankole.vercel.app](https://joshuabankole.vercel.app)"
QA_REPO = "[github.com/TheApeAcademy/qa-engineering-portfolio](https://github.com/TheApeAcademy/qa-engineering-portfolio)"
CHAMPZZ, TOWN = "[champzz.vercel.app](https://champzz.vercel.app)", "[champzz.vercel.app/tour](https://champzz.vercel.app/tour)"
TOT = "[this-or-that-fawn-rho.vercel.app](https://this-or-that-fawn-rho.vercel.app)"
MALIK = "[malikaroma.vercel.app](https://malikaroma.vercel.app)"
IDAKE = "[zebraish-3d-headphones.vercel.app](https://zebraish-3d-headphones.vercel.app)"

EDUCATION = ("Education and training", [
    ("BSc Cyber Security, Precious Cornerstone University, Ibadan", "2022 – 2026", None, []),
    ("SIWES industrial training, NIIT Abuja: cyber operations and AI", "Apr 2025 – Oct 2025", None, []),
])
CLIENTS = "Delivered **12 client websites and applications across 8 industries**, including a paid children's ministry platform, Malik's Aroma (London perfume oils), Malaak (abayas) and Hot Chef (restaurant)."

EARLIER = ("", "", "**Earlier:** Python developer, trading bots (Mar – Dec 2024); Ape Academy, my first product (Jan 2025)", [])

CVS = {
"Developer": dict(
    title="Software Developer · Full-Stack Web",
    links=f"{SITE} · [github.com/TheApeAcademy](https://github.com/TheApeAcademy)",
    profile="Full-stack developer and founder of Zebraish Studio. I take products from idea to live: database, payments, interface, tests and handover. I build with AI coding agents and treat their output like any other code: I review it, test it and reject what is wrong. BSc in Cyber Security.",
    skills=[
        ("Languages", "TypeScript, JavaScript, SQL, Java, Python"),
        ("Front end", "Next.js, React, Tailwind CSS, Three.js, accessible and mobile-first interfaces"),
        ("Back end", "Node.js, PostgreSQL, Supabase (Auth, Storage, Edge Functions, Row-Level Security), REST, Flutterwave payments and webhooks"),
        ("Quality and delivery", "Playwright, Vitest, pgTAP, Selenium, GitHub Actions, Git, Vercel, Claude Code"),
    ],
    sections=[("Experience", [
        ("Founder and developer, Zebraish Studio", "Jun 2025 – Present", "Websites and full-stack web applications for clients, and my own products · [zebraish.com](https://zebraish.com)", [
            CLIENTS,
            "Typical delivery from two weeks: I design the PostgreSQL schema with Row-Level Security on every table, build, test, deploy and hand over.",
        ]),
        EARLIER,
    ]), ("Products I built", [
        ("Champzz: platform for kids' clubs and children's ministries", "Launched Nov 2026", f"Founder and developer · Next.js, TypeScript, Supabase, Three.js, Playwright, pgTAP · {CHAMPZZ}", [
            "**Over 500 kids on the platform.** Began as a paid build for a ministry in Abuja; now a SaaS for kids' clubs and ministries.",
            "**No club can read another's data:** 0 rows leaked across 68 tables and 5 roles, tested in production.",
            "Built trial-to-paid billing on Flutterwave with verified webhooks applied only once, and username and picture-PIN sign-in for kids who have no email.",
        ]),
        ("This or That: voting app", "Launched Dec 2026", f"Developer · Next.js, Supabase, Edge Functions, Three.js · {TOT}", [
            "**Votes build a shareable \"Preference DNA\"**, with duels, groups and a play mode, behind passkeys, MFA and rate limits enforced in the database.",
            "**Found and fixed a critical flaw before launch** that let any user make themselves an administrator.",
        ]),
        ("DOBERMAN: deepfake and scam detection", "Built · being upgraded", "Project lead and developer · React, TypeScript, Supabase Edge Functions", [
            "Checks images, video, audio and text through existing detection APIs in one app, with a browser extension and a Telegram bot.",
        ]),
    ])]),

"3D_Web": dict(
    title="3D Web Developer · Three.js and Blender",
    links=f"{SITE} · 3D work: [zebraish.com/3d](https://zebraish.com/3d)",
    profile="I build interactive 3D for the web, entirely with code. I model and render in Blender through Python scripts and bring it to life in the browser with Three.js, so every asset can be rebuilt from its script. I direct AI coding agents and check each result against the reference before it ships. Founder of Zebraish Studio, BSc in Cyber Security.",
    skills=[
        ("3D for the web", "Three.js, React Three Fiber, GLSL shaders, GSAP, Lenis, glTF models with mesh compression"),
        ("3D production", "Blender with Python (bpy), Cycles rendering, procedural modelling, lighting, rigid-body and cloth simulation in Python"),
        ("Web", "TypeScript, JavaScript, Next.js, React, Node.js, Supabase, Vercel, Git"),
        ("Performance and quality", "quality levels by device, reduced-motion and still-image fallbacks, Playwright, accessibility testing"),
    ],
    sections=[("3D projects", [
        ("Malik's Aroma: 3D shop for a London perfume oil house", "Client · 2026", f"Next.js, Three.js, Blender, Python · {MALIK}", [
            "**A live 3D bottle that customers can turn** travels down the page of a shop with 44 oils, with smoke drawn in the browser.",
            "**Modelled and rendered his bottles in Blender with Python scripts**, matching the crown, label and glass of the real ones.",
            "Now making a 3-minute 3D film for his counter screen, with falling bottles and silk driven by simulated physics.",
        ]),
        ("Champ Town: the 3D world inside Champzz", "2026", f"Founder and developer · Three.js, TypeScript, Next.js · {TOWN}", [
            "**A town kids can walk around in the browser**, with homes, a school, animals, weather, voices and a night mode, inside a platform with over 500 kids.",
            "**Built to run on budget phones:** three quality levels set resolution, shadows, grass and frame rate, and the town steps down by itself when a device struggles.",
        ]),
        ("Idake: 3D headphones", "Zebraish concept · 2026", f"React Three Fiber, GSAP, Next.js · {IDAKE}", [
            "**Visitors travel inside the headphones and hear what each part does,** then take them apart and change the finish. The model, the sounds and the music are all made in code.",
            "**First visit is about 550 KB,** and the whole story switches to pictures if 3D cannot run.",
        ]),
    ]), ("Experience", [
        ("Founder and developer, Zebraish Studio", "Jun 2025 – Present", None, [
            "Delivered **12 client websites and applications across 8 industries**, from first idea to handover.",
        ]),
        EARLIER,
    ])]),

"QA": dict(
    title="QA Automation and AI Evaluation Engineer",
    links=f"{SITE} · Evidence: {QA_REPO}",
    profile="QA engineer who also builds. I test live products in production with every user role, and record each run, defect and result in a public repository. I build automation in Playwright (TypeScript) and Selenium (Java), and I evaluate AI-written code against specs and tests. Founder of Zebraish Studio, BSc in Cyber Security.",
    skills=[
        ("Automation", "Playwright (TypeScript), Selenium 4 (Java 21), Cucumber (BDD), JUnit 5, Vitest, page objects, GitHub Actions"),
        ("API, security, data", "Postman, Newman, REST, OWASP API Top 10, access control, pgTAP, PostgreSQL, Supabase Row-Level Security"),
        ("Test design", "risk-based plans, boundary values, equivalence partitioning, decision tables, pairwise, exploratory, WCAG 2.1 AA with axe-core"),
        ("AI evaluation", "grading AI-written code against specs, writing correction prompts, spotting invented APIs and silent regressions"),
    ],
    sections=[("QA experience", [
        ("Champzz: QA and test automation on my own live platform", "Nov – Dec 2026", f"Playwright, pgTAP, PostgreSQL, Supabase · {CHAMPZZ}", [
            "**0 rows leaked across 68 tables and 5 roles** in production, on a platform with over 500 kids. All 108 role and page checks matched the specification.",
            "**Found 5 defects** (4 Medium, 1 Low), including sign-up abuse, account enumeration and an information leak in a database function.",
            "**Brought both test suites back to green:** 21 failures triaged to 15 stale tests, 1 environment issue and 0 product bugs.",
        ]),
        ("This or That: pre-launch QA with AI test agents", "Dec 2026", f"Playwright, axe-core, SQL, Claude Code · {TOT}", [
            "**Found and fixed a critical flaw before launch** that let any user make themselves an administrator.",
            "**123 of 124 checks passed** in a four-agent suite I directed, covering API, data, security, UI and accessibility.",
        ]),
        ("Automation frameworks and QA tools", "2026", "[qa-scout.vercel.app](https://qa-scout.vercel.app)", [
            "**168 Playwright tests** for UI, API and accessibility, and **18 Selenium scenarios** in Java (16 run in CI, 2 need a login).",
            "**QA Scout, a live bot** that checks any page for broken links and 30 security, accessibility and SEO rules, then writes the bug reports.",
        ]),
    ]), ("Development experience", [
        ("Founder and developer, Zebraish Studio", "Jun 2025 – Present", "Next.js, React, TypeScript, Supabase · [zebraish.com](https://zebraish.com)", [
            "Delivered **12 client websites and applications across 8 industries**, built and tested.",
        ]),
        EARLIER,
    ])]),
}

CVS["ES"] = dict(
    lang="es", file="Joshua_Bankole_CV_ES", heads=("Perfil", "Competencias"), place="Abuja, Nigeria · Disponible para trabajo en remoto o reubicación",
    title="Ingeniero de Automatización QA y Evaluación de IA",
    links=f"{SITE.replace('.app)', '.app/es)')} · Evidencias: {QA_REPO}",
    profile="Ingeniero de QA que también desarrolla. Pruebo productos reales en producción con cada rol de usuario y registro cada ejecución, defecto y resultado en un repositorio público. Automatizo con Playwright (TypeScript) y Selenium (Java) y evalúo código escrito por IA. Fundador de Zebraish Studio, graduado en Ciberseguridad.",
    skills=[
        ("Automatización", "Playwright (TypeScript), Selenium 4 (Java 21), Cucumber (BDD), JUnit 5, Vitest, GitHub Actions"),
        ("API, seguridad y datos", "Postman, Newman, REST, OWASP API Top 10, control de acceso, pgTAP, PostgreSQL, Supabase"),
        ("Diseño de pruebas", "planes basados en riesgo, valores límite, tablas de decisión, pairwise, exploratorias, WCAG 2.1 AA"),
        ("Desarrollo", "TypeScript, Next.js, React, Node.js, Supabase, Three.js, Blender con Python, Claude Code"),
        ("Idiomas", "inglés profesional (idioma de trabajo), español básico, en aprendizaje"),
    ],
    sections=[("Experiencia en QA", [
        ("Champzz: QA de mi propia plataforma en producción", "nov – dic 2026", f"Playwright, pgTAP, PostgreSQL, Supabase · {CHAMPZZ}", [
            "**0 filas filtradas en 68 tablas y 5 roles** en producción, en una plataforma con más de 500 niños.",
            "**5 defectos encontrados** (4 medios, 1 bajo), entre ellos abuso del registro y una fuga de información.",
            "**Ambas suites de nuevo en verde:** 21 fallos analizados, 0 bugs del producto.",
        ]),
        ("This or That: QA previo al lanzamiento con agentes de IA", "dic 2026", f"Playwright, axe-core, SQL, Claude Code · {TOT}", [
            "**Encontré y corregí un fallo crítico antes del lanzamiento** que permitía a cualquier usuario hacerse administrador.",
            "**123 de 124 comprobaciones superadas** en una suite de cuatro agentes que dirigí.",
        ]),
        ("Frameworks y herramientas de QA", "2026", "[qa-scout.vercel.app](https://qa-scout.vercel.app)", [
            "**168 pruebas con Playwright** y **18 escenarios con Selenium** en Java (16 en CI, 2 necesitan credenciales).",
            "**QA Scout, un bot en producción** que revisa cualquier página y redacta los informes de defectos.",
        ]),
    ]), ("Experiencia en desarrollo", [
        ("Fundador y desarrollador, Zebraish Studio", "jun 2025 – actualidad", "Next.js, React, TypeScript, Supabase · [zebraish.com](https://zebraish.com)", [
            "**12 webs y aplicaciones para clientes en 8 sectores**, construidas, probadas y entregadas.",
        ]),
        ("", "", "**Antes:** desarrollador Python, bots de trading (mar – dic 2024); Ape Academy, mi primer producto (ene 2025)", []),
    ])],
    education=("Formación", [
        ("Grado (BSc) en Ciberseguridad, Precious Cornerstone University, Ibadan", "2022 – 2026", None, []),
        ("Prácticas SIWES, NIIT Abuja: ciberoperaciones e IA", "abr 2025 – oct 2025", None, []),
    ]))

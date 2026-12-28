"""The words of the four CVs, as long as they need to be. Shared facts are written once, so they cannot disagree.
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

ZEBRAISH = "[zebraish.com](https://zebraish.com)"
STUDIO = ("Founder and developer, Zebraish Studio", "Jun 2025 – Present", f"Websites and full-stack web applications for clients, and my own products · {ZEBRAISH}", [
    "Delivered **12 client websites and applications across 8 industries**, including a paid children's ministry platform, Malik's Aroma (London perfume oils), Christian Prieto (creator, Barcelona), Malaak (abayas) and Hot Chef (restaurant).",
    "Typical delivery from two weeks: I build, test, deploy and hand over each project myself.",
    "Design PostgreSQL schemas with Row-Level Security on every table, and integrate Flutterwave payments with verified webhooks and credentials kept on the server.",
])
APE = ("Ape Academy: my first product", "Jan 2025 · being rebuilt", "Founder and developer · React, TypeScript, Supabase, Flutterwave", ["Built and launched on my own, with accounts, a database and live Flutterwave payments."])
BOTS = ("Python developer: trading bots", "Mar – Dec 2024", None, [])
EDUCATION = ("Education and training", [
    ("BSc Cyber Security, Precious Cornerstone University, Ibadan", "2022 – 2026", "Department of Computer Science, Faculty of Pure and Applied Science. Completed August 2026.", []),
    ("SIWES industrial training, NIIT Abuja", "Apr 2025 – Oct 2025", "Six months in cyber operations (main focus) and AI, with networking, penetration-testing and malware-awareness modules and introductory Python.", []),
])

D_CHAMPZZ = ("Champzz: platform for kids' clubs and children's ministries", "Launched Nov 2026", f"Founder and developer · Next.js, TypeScript, Supabase, Three.js, Playwright, pgTAP · {CHAMPZZ}", [
    "**Over 500 kids on the platform.** Began as a paid build for a ministry in Abuja; after pitching about 40 churches, I rebuilt it as a SaaS for kids' clubs and children's ministries.",
    "**No club can read another's data:** 0 rows leaked across 68 tables and 5 roles, tested in production.",
    "**Accounts that never lose data:** trial, active, 7-day grace, read-only and suspended.",
    "**Sign-in for kids with no email:** a username and picture PIN, with a lockout that doubles each time. Consent is recorded for every child.",
    "**Flutterwave checkout** with a webhook that is verified, applied once and checks the amount.",
    "1,142 database checks and 60 end-to-end tests run on every change.",
])
D_TOT = ("This or That: voting app", "Launched Dec 2026", f"Developer · Next.js, Supabase, Edge Functions, Flutterwave, Three.js · {TOT}", [
    "**Votes build a shareable \"Preference DNA\"**, with duels, groups and a play mode, across 135 database migrations.",
    "Passkeys (WebAuthn), MFA with backup codes, moderation, blocks and mutes, and rate limits enforced in the database.",
    "**Found and fixed a critical flaw before launch** that let any user make themselves an administrator.",
])
D_DOB = ("DOBERMAN: deepfake and scam detection", "Built · being upgraded", "Project lead and developer · React, TypeScript, Supabase Edge Functions", [
    "Checks images, video, audio and text for manipulation through existing detection APIs in one app, with a browser extension and a Telegram bot.",
    "Reviewed the code of its 18 deployed serverless functions against the OWASP API Top 10: 6 security findings, logged for live confirmation.",
])
D_SCOUT = ("QA Scout: a bot that tests web pages", "Live · 2026", "TypeScript, Node.js, Vercel, Vitest, Playwright · [qa-scout.vercel.app](https://qa-scout.vercel.app)", [
    "Checks any page for broken links and 30 security, accessibility, SEO and performance rules, then writes each failure as a bug report. Has a JSON API, blocks requests to private networks, and is covered by 100 automated tests.",
])
T_MALIK = ("Malik's Aroma: 3D shop for a London perfume oil house", "Client · 2026", f"Next.js, Three.js, Blender, Python · {MALIK}", [
    "**A live 3D bottle that customers can turn** travels down the page of a shop with 44 oils, with smoke drawn in the browser.",
    "**Modelled and rendered his bottles in Blender with Python scripts**, matching the crown, label and glass of the real ones.",
    "Now making a 3-minute 3D film for his counter screen, with falling bottles and silk driven by simulated physics.",
])
T_TOWN = ("Champ Town: the 3D world inside Champzz", "2026", f"Founder and developer · Three.js, TypeScript, Next.js · {TOWN}", [
    "**A town kids can walk around in the browser**, with homes, a school, animals, weather, voices and a night mode, inside a platform with over 500 kids.",
    "**Built to run on budget phones:** three quality levels set resolution, shadows, grass and frame rate, and the town steps down by itself when a device struggles.",
])
T_IDAKE = ("Idake: 3D headphones", "Zebraish concept · 2026", f"React Three Fiber, GSAP, Next.js · {IDAKE}", [
    "**Visitors travel inside the headphones and hear what each part does,** then take them apart and change the finish. The model, the sounds and the music are all made in code.",
    "**First visit is about 550 KB,** and the whole story switches to pictures if 3D cannot run.",
])
T_ZEB = ("Zebraish 3D page", "2026", "Three.js, Next.js · [zebraish.com/3d](https://zebraish.com/3d)", ["My studio's own 3D page: products that visitors pick up, turn and pull apart in the browser."])

Q_CHAMPZZ = ("Champzz: QA and test automation on my own live platform", "Nov – Dec 2026", f"Playwright, pgTAP, PostgreSQL, Supabase · {CHAMPZZ}", [
    "**0 rows leaked across 68 tables and 5 roles** (anonymous, 2 club admins, parent, kid) in production, on a platform with over 500 kids. Every test account was created through the real interface.",
    "Built an access-control matrix of 108 role and page checks; all 108 matched the specification.",
    "Tested 27 PostgreSQL functions for broken object-level authorisation, with checksums before and after every write test.",
    "**Found and documented 5 defects** (4 Medium, 1 Low), including sign-up abuse (35 accounts in 260 seconds), account enumeration and an information leak in a database function.",
    "**Brought both test suites back to green:** pgTAP from 1,134 of 1,141 to 1,142 of 1,142, and Playwright from 46 of 60 to 60 of 60. The 21 failures were 15 stale tests, 1 environment issue and 0 product bugs.",
    "Accessibility testing with axe-core on 9 public pages: 3 failed WCAG 2.1 AA, logged with fixes.",
    "Full test documents: strategy, plan, 72 traced cases, execution log, defects and summary report.",
])
Q_TOT = ("This or That: pre-launch QA with AI test agents", "Dec 2026", f"Playwright, axe-core, SQL, Claude Code · {TOT}", [
    "**Found and fixed a critical flaw before launch** that let any user make themselves an administrator.",
    "**123 of 124 checks passed** in a four-agent suite I directed, covering API, data, security, UI and accessibility, run against a throwaway copy of the backend.",
    "Caught a live photo outage that every automated test had missed, and added that check to the release process.",
])
Q_AI = ("Directing and evaluating AI coding agents", "2026", "Claude Code, across client sites and my own products", [
    "I grade AI output the way I grade a test run: does it meet the spec, do the tests pass for the right reason, did it break something it wasn't asked to touch, and is its summary true.",
    "I set the brief, check each result against the client's references, and reject or correct what misses. Every change is reviewed and tested before it ships.",
])
Q_TOOLS = ("Automation frameworks and QA tools", "2026", "Evidence for each one is in the QA repository", [
    "**Playwright (TypeScript):** 168 UI, API and accessibility tests across SauceDemo, Restful-Booker, Champzz and the Spotify Web API, with page objects, fixtures and tags.",
    "**Selenium 4, Cucumber and JUnit 5 (Java 21):** 18 scenarios covering Champzz sign-in, Zebraish form checks and SauceDemo checkout. 16 run in CI, 2 need a login.",
    "**API testing:** 35 Playwright tests on Restful-Booker, and a Postman collection run in Newman (37 of 37 assertions).",
    "**QA Scout** ([qa-scout.vercel.app](https://qa-scout.vercel.app)), a live bot that checks any page for broken links and 30 security, accessibility, SEO and performance rules, then writes the bug reports. 100 automated tests.",
    "**Bug report bot:** matched manual triage on 10 of 10 root causes. **Test case generator:** four test design techniques in one tool.",
    "**Manual testing:** 113 test cases for Spotify, Amazon and Tinder; 17 Spotify cases executed (14 passed, 3 invalid).",
    "**CI (GitHub Actions):** the Playwright, Selenium and unit test suites run on every push.",
])

CVS = {
"Developer": dict(
    title="Software Developer · Full-Stack Web",
    links=f"{SITE} · [github.com/TheApeAcademy](https://github.com/TheApeAcademy)",
    profile="Full-stack developer and founder of Zebraish Studio. I take products from idea to live: database, payments, interface, tests and handover. I build with AI coding agents and treat their output like any other code: I review it, test it and reject what is wrong. BSc in Cyber Security.",
    skills=[
        ("Languages", "TypeScript, JavaScript, SQL, Java, Python"),
        ("Front end", "Next.js, React, Tailwind CSS, Three.js, accessible and mobile-first interfaces"),
        ("Back end", "Node.js, PostgreSQL, Supabase (Auth, Storage, Edge Functions, Row-Level Security), REST, Flutterwave payments and webhooks"),
        ("Security", "access control, multi-tenant isolation, passkeys (WebAuthn), MFA, rate limiting, OWASP API Top 10"),
        ("Testing", "Playwright, Vitest, pgTAP, Selenium, Postman, axe-core"),
        ("Tools", "Git, GitHub Actions, Vercel, Claude Code, Blender with Python"),
    ],
    sections=[("Experience", [STUDIO]), ("Products I built", [D_CHAMPZZ, D_TOT, D_DOB, D_SCOUT]), ("3D on the web", [T_MALIK, T_TOWN, T_IDAKE]), ("Earlier work", [APE, BOTS])]),

"3D_Web": dict(
    title="3D Web Developer · Three.js and Blender",
    links=f"{SITE} · 3D work: [zebraish.com/3d](https://zebraish.com/3d)",
    profile="I build interactive 3D for the web, entirely with code. I model and render in Blender through Python scripts and bring it to life in the browser with Three.js, so every asset can be rebuilt from its script. I direct AI coding agents and check each result against the reference before it ships. Founder of Zebraish Studio, BSc in Cyber Security.",
    skills=[
        ("3D for the web", "Three.js, React Three Fiber, GLSL shaders, GSAP, Lenis, glTF models with mesh compression"),
        ("3D production", "Blender with Python (bpy), Cycles rendering, procedural modelling, lighting, rigid-body and cloth simulation in Python"),
        ("Web", "TypeScript, JavaScript, Next.js, React, Tailwind CSS, Node.js, PostgreSQL, Supabase, Vercel, Git"),
        ("Performance and quality", "quality levels by device, reduced-motion and still-image fallbacks, Playwright, accessibility testing"),
    ],
    sections=[("3D projects", [T_MALIK, T_TOWN, T_IDAKE, T_ZEB]), ("Experience", [STUDIO]), ("Other products I built", [D_CHAMPZZ, D_TOT, D_DOB]), ("Earlier work", [APE, BOTS])]),

"QA": dict(size=10,
    title="QA Automation and AI Evaluation Engineer",
    links=f"{SITE} · Evidence: {QA_REPO}",
    profile="QA engineer who also builds. I test live products in production with every user role, and record each run, defect and result in a public repository. I build automation in Playwright (TypeScript) and Selenium (Java), and I evaluate AI-written code against specs and tests. Founder of Zebraish Studio, BSc in Cyber Security.",
    skills=[
        ("Automation", "Playwright (TypeScript), Selenium WebDriver 4 (Java 21), Cucumber (BDD), JUnit 5, Maven, Vitest, page objects, fixtures and tags, GitHub Actions"),
        ("AI evaluation", "grading AI-written code and answers against specs, writing correction prompts, spotting invented APIs, silent regressions and unsafe shortcuts, prompt-injection awareness"),
        ("API, security, data", "Postman, Newman, REST, OWASP API Top 10, access control and tenant isolation, pgTAP, PostgreSQL, Supabase Row-Level Security"),
        ("Test design", "risk-based plans, equivalence partitioning, boundary values, decision tables, pairwise, exploratory, regression, defect and summary reports, WCAG 2.1 AA with axe-core"),
        ("Engineering", "TypeScript, JavaScript, SQL, Java, Next.js, React, Node.js, Supabase, Three.js, Git, Vercel"),
    ],
    sections=[("QA experience", [Q_CHAMPZZ, Q_TOT, Q_AI, Q_TOOLS]), ("Development experience", [STUDIO, D_CHAMPZZ, D_TOT, D_DOB]), ("Earlier work", [APE, BOTS])]),
}

CVS["ES"] = dict(size=10,
    lang="es", file="Joshua_Bankole_CV_ES", heads=("Perfil", "Competencias"), place="Abuja, Nigeria · Disponible para trabajo en remoto o reubicación",
    title="Ingeniero de Automatización QA y Evaluación de IA",
    links=f"{SITE.replace('.app)', '.app/es)')} · Evidencias: {QA_REPO}",
    profile="Ingeniero de QA que también desarrolla. Pruebo productos reales en producción con cada rol de usuario y registro cada ejecución, defecto y resultado en un repositorio público. Automatizo con Playwright (TypeScript) y Selenium (Java) y evalúo código escrito por IA frente a especificaciones y pruebas. Fundador de Zebraish Studio, graduado en Ciberseguridad.",
    skills=[
        ("Automatización", "Playwright (TypeScript), Selenium WebDriver 4 (Java 21), Cucumber (BDD), JUnit 5, Maven, Vitest, page objects, GitHub Actions"),
        ("Evaluación de IA", "calificar código y respuestas de IA frente a especificaciones, escribir prompts de corrección, detectar APIs inventadas, regresiones silenciosas y atajos inseguros"),
        ("API, seguridad y datos", "Postman, Newman, REST, OWASP API Top 10, control de acceso y aislamiento entre tenants, pgTAP, PostgreSQL, Supabase"),
        ("Diseño de pruebas", "planes basados en riesgo, particiones de equivalencia, valores límite, tablas de decisión, pairwise, exploratorias, regresión, informes de defectos, WCAG 2.1 AA con axe-core"),
        ("Desarrollo", "TypeScript, JavaScript, SQL, Java, Next.js, React, Node.js, Supabase, Three.js, Blender con Python, Claude Code"),
        ("Idiomas", "inglés profesional (idioma de trabajo), español básico, en aprendizaje"),
    ],
    sections=[("Experiencia en QA", [
        ("Champzz: QA de mi propia plataforma en producción", "nov – dic 2026", f"Playwright, pgTAP, PostgreSQL, Supabase · {CHAMPZZ}", [
            "**0 filas filtradas en 68 tablas y 5 roles** (anónimo, 2 administradores de club, padre o madre, niño) en producción, en una plataforma con más de 500 niños. Todas las cuentas de prueba se crearon desde la interfaz real.",
            "Matriz de control de acceso con 108 comprobaciones de rol y página; las 108 coincidieron con la especificación.",
            "Probé 27 funciones de PostgreSQL en busca de fallos de autorización a nivel de objeto, con sumas de verificación antes y después de cada escritura.",
            "**5 defectos encontrados y documentados** (4 medios, 1 bajo), entre ellos abuso del registro (35 cuentas en 260 segundos), enumeración de cuentas y una fuga de información.",
            "**Ambas suites de nuevo en verde:** pgTAP de 1.134 de 1.141 a 1.142 de 1.142, y Playwright de 46 de 60 a 60 de 60. Los 21 fallos eran 15 pruebas obsoletas, 1 problema de entorno y 0 bugs del producto.",
            "Accesibilidad con axe-core en 9 páginas públicas: 3 no cumplían WCAG 2.1 AA, registradas con su corrección.",
            "Documentación completa: estrategia, plan, 72 casos trazados, registro de ejecución, defectos e informe resumen.",
        ]),
        ("This or That: QA previo al lanzamiento con agentes de IA", "dic 2026", f"Playwright, axe-core, SQL, Claude Code · {TOT}", [
            "**Encontré y corregí un fallo crítico antes del lanzamiento** que permitía a cualquier usuario hacerse administrador.",
            "**123 de 124 comprobaciones superadas** en una suite de cuatro agentes que dirigí: API, datos, seguridad, interfaz y accesibilidad, contra una copia desechable del backend.",
            "Detecté una caída de fotos en producción que ninguna prueba automática había visto, y añadí esa comprobación al proceso de lanzamiento.",
        ]),
        ("Dirección y evaluación de agentes de programación de IA", "2026", "Claude Code, en webs de clientes y productos propios", [
            "Califico lo que produce la IA como una ejecución de pruebas: si cumple la especificación, si las pruebas pasan por la razón correcta, si rompió algo que no debía tocar y si su resumen es cierto.",
            "Cada cambio se revisa y se prueba antes de publicarse.",
        ]),
        ("Frameworks y herramientas de QA", "2026", "Las evidencias de cada uno están en el repositorio de QA", [
            "**Playwright (TypeScript):** 168 pruebas de interfaz, API y accesibilidad en SauceDemo, Restful-Booker, Champzz y la API web de Spotify.",
            "**Selenium 4, Cucumber y JUnit 5 (Java 21):** 18 escenarios; 16 se ejecutan en CI y 2 necesitan credenciales.",
            "**Pruebas de API:** 35 pruebas con Playwright y una colección de Postman ejecutada en Newman (37 de 37 aserciones).",
            "**QA Scout** ([qa-scout.vercel.app](https://qa-scout.vercel.app)), un bot en producción que revisa cualquier página con 30 reglas de seguridad, accesibilidad, SEO y rendimiento y redacta los informes de defectos. 100 pruebas automatizadas.",
            "**Bot de informes de bugs:** coincidió con el triaje manual en 10 de 10 causas raíz. **Generador de casos de prueba:** cuatro técnicas de diseño en una herramienta.",
            "**Pruebas manuales:** 113 casos para Spotify, Amazon y Tinder; 17 casos de Spotify ejecutados (14 superados, 3 inválidos).",
        ]),
    ]), ("Experiencia en desarrollo", [
        ("Fundador y desarrollador, Zebraish Studio", "jun 2025 – actualidad", f"Webs y aplicaciones para clientes, y productos propios · {ZEBRAISH}", [
            "**12 webs y aplicaciones para clientes en 8 sectores**, entre ellas una plataforma de pago para un ministerio infantil, Malik's Aroma (aceites de perfume, Londres), Christian Prieto (creador, Barcelona), Malaak (abayas) y Hot Chef (restaurante).",
            "Entrega habitual desde dos semanas: construyo, pruebo, publico y entrego cada proyecto.",
            "Esquemas de PostgreSQL con Row-Level Security en cada tabla y pagos con Flutterwave mediante webhooks verificados.",
        ]),
        ("Champzz: plataforma para clubes y ministerios infantiles", "Lanzado nov 2026", f"Fundador y desarrollador · Next.js, TypeScript, Supabase, Three.js · {CHAMPZZ}", [
            "**Más de 500 niños en la plataforma.** Empezó como un encargo de pago para un ministerio de Abuja; hoy es un SaaS para varias organizaciones.",
            "Inicio de sesión sin correo con usuario y PIN de imágenes, consentimiento registrado para cada niño y pagos con Flutterwave.",
        ]),
        ("This or That: app de votaciones", "Lanzado dic 2026", f"Desarrollador · Next.js, Supabase, Edge Functions, Three.js · {TOT}", [
            "Los votos construyen un \"Preference DNA\" que se puede compartir, con duelos, grupos y modo de juego. Passkeys, MFA y límites de uso aplicados en la base de datos.",
        ]),
        ("DOBERMAN: detección de deepfakes y estafas", "Construido · en mejora", "Líder de proyecto y desarrollador · React, TypeScript, Supabase Edge Functions", [
            "Analiza imágenes, vídeo, audio y texto con APIs de detección existentes en una sola app, con extensión de navegador y bot de Telegram.",
            "Revisé el código de sus 18 funciones frente al OWASP API Top 10: 6 hallazgos de seguridad, pendientes de confirmar en vivo.",
        ]),
    ]), ("Trabajo anterior", [
        ("Ape Academy: mi primer producto", "ene 2025 · en reconstrucción", "Fundador y desarrollador · React, TypeScript, Supabase, Flutterwave", ["Construido y lanzado por mi cuenta, con cuentas de usuario, base de datos y pagos reales con Flutterwave."]),
        ("Desarrollador Python: bots de trading", "mar – dic 2024", None, []),
    ])],
    education=("Formación", [
        ("Grado (BSc) en Ciberseguridad, Precious Cornerstone University, Ibadan", "2022 – 2026", "Departamento de Informática. Finalizado en agosto de 2026.", []),
        ("Prácticas SIWES, NIIT Abuja", "abr 2025 – oct 2025", "Seis meses de ciberoperaciones (enfoque principal) e IA, con módulos de redes, pruebas de penetración y malware, e introducción a Python.", []),
    ]))

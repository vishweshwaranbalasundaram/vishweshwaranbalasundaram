<div align="center">

<img src="assets/mc/banner.svg" width="100%" alt="Vishweshwaran V: software engineer, ML and generative AI, in a pixel-art night scene"/>

<a href="#about"><img src="assets/mc/hotbar-1.svg" width="84" alt="About"/></a>
<a href="#stats"><img src="assets/mc/hotbar-2.svg" width="84" alt="Stats"/></a>
<a href="#builds"><img src="assets/mc/hotbar-3.svg" width="84" alt="Builds"/></a>
<a href="#achievements"><img src="assets/mc/hotbar-4.svg" width="84" alt="Achievements"/></a>
<a href="#side-quests"><img src="assets/mc/hotbar-5.svg" width="84" alt="Side quests"/></a>
<a href="#inventory"><img src="assets/mc/hotbar-6.svg" width="84" alt="Tech stack"/></a>
<a href="#world"><img src="assets/mc/hotbar-7.svg" width="84" alt="Contribution world"/></a>
<a href="https://www.linkedin.com/in/vishweshwaran-v-448a393a9"><img src="assets/mc/hotbar-8.svg" width="84" alt="LinkedIn"/></a>
<a href="https://leetcode.com/u/VISHWESHWARANV/"><img src="assets/mc/hotbar-9.svg" width="84" alt="LeetCode"/></a>

</div>

<img src="assets/mc/chat.svg" width="100%" alt="Game chat: Vishweshwaran joined the game. He builds ML systems and backends, released Attend-IQ V2, built AegisKEV to forecast CVE exploitation, is crafting FreshCast on an ESP32-CAM, and is open to SWE and ML internships."/>

<a name="stats"></a>
<div align="center">
<img src="assets/mc/stats.svg" width="49%" alt="Player stats: LeetCode problems solved by difficulty, GitHub stars, repositories and followers"/>
<img src="assets/mc/daily.svg" width="49%" alt="Daily status: today's quest, what I'm building and my GitHub activity over the last 10 days"/>
<br/>
<sub>Both cards are redrawn every night at 00:00 IST by a GitHub Action in this repo.</sub>
</div>

<img src="assets/mc/biome-plains.svg" width="100%" alt=""/>

<a name="about"></a>
## <img src="assets/mc/block-grass.svg" width="30" alt=""/> About me

I'm a Computer Science and Engineering student at **Rajalakshmi Engineering College, Chennai** (class of 2029) and a Tech Associate at **Devs REC**.

I like projects where the result can be checked: ML models evaluated on time-split holdouts with leakage tests, backends with migrations and CI, and guardrails that decide what an AI agent is allowed to do. I'm looking for **software engineering and ML internships**.

- **Focus:** backend engineering, applied ML, and safety layers for LLM agents
- **Right now:** building FreshCast, an ESP32-CAM project that estimates how many days a fruit has left
- **Practising:** data structures and algorithms in Java and Python

<img src="assets/mc/biome-desert.svg" width="100%" alt=""/>

<a name="builds"></a>
## <img src="assets/mc/block-crafting.svg" width="30" alt=""/> Featured builds

<table>
<tr>
<td width="50%" valign="top">

### [AegisKEV](https://github.com/vishweshwaranbalasundaram/AegisKEV)
**Forecasting which new CVEs will be exploited**

<img src="assets/mc/recipe-aegiskev.svg" width="100%" alt="Crafting recipe: Python, LightGBM and FastAPI make AegisKEV"/>

Predicts whether a newly published CVE will be added to CISA's Known Exploited Vulnerabilities catalog within 180 days, using only data available the day after disclosure.

- LightGBM tuned with Optuna, Platt-calibrated, with split conformal sets that send unclear cases to a human and SHAP explanations for every score
- 7 anti-leakage guardrails covered by the pytest suite
- On a 2025–26 holdout the repo reports 0.863 ROC-AUC and 4.1× the PR-AUC of an EPSS-only baseline
- FastAPI service, Next.js analyst workbench, MLflow tracking, Docker Compose

`Python` `LightGBM` `FastAPI` `Next.js` `MLflow` `Docker`

</td>
<td width="50%" valign="top">

### [Attend-IQ](https://github.com/vishweshwaranbalasundaram/Attend-IQ)
**Full-stack attendance platform for students and staff**

<img src="assets/mc/recipe-attendiq.svg" width="100%" alt="Crafting recipe: Java, Spring Boot and MySQL make Attend-IQ"/>

Started as a Java and JDBC console app and grew into a web platform with separate student and staff workspaces.

- Spring Boot REST API that verifies Firebase ID tokens and resolves roles server-side
- QR check-in with signed, rotating tokens plus server-side geofence and GPS-accuracy checks against proxy attendance
- On-duty and medical requests, audit logs, attendance eligibility bands
- MySQL with Flyway migrations; GitHub Actions runs `mvn verify` against MySQL 8.4

`Java` `Spring Boot` `MySQL` `Flyway` `Next.js` `Firebase`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Paytrix](https://github.com/vishweshwaranbalasundaram/paytrix1)
**Safety layer between an AI shopping agent and the payment gateway**

<img src="assets/mc/recipe-paytrix.svg" width="100%" alt="Crafting recipe: FastAPI, safety policies and a hash-chained ledger make Paytrix"/>

Built for a Razorpay hackathon. Every purchase an agent attempts goes through a policy kernel before any charge is made.

- Agent identity keys, idempotency and replay protection
- Price sentinel (blocks markups above 10%), velocity governor, intent-to-authority scoring, step-up confirmation
- SHA-256 hash-chained audit ledger and a receipt proving a blocked charge never reached the gateway
- FastAPI and SQLAlchemy backend with a Next.js dashboard; payments run against a mock gateway

`Python` `FastAPI` `SQLAlchemy` `PostgreSQL` `Next.js`

</td>
<td width="50%" valign="top">

### [HackTrail](https://github.com/vishweshwaranbalasundaram/hacktrail) · [live](https://hacktrail.vercel.app/)
**Finder for hackathons and tech events across India**

<img src="assets/mc/recipe-hacktrail.svg" width="100%" alt="Crafting recipe: HTML, CSS and JavaScript make HackTrail"/>

- Filters by state, date range, level and category, with shareable filter links
- Optional proximity sort using the Haversine distance from your location
- Reads a live Google Sheet feed and falls back to a hand-checked dataset if the feed is down
- Scoped search links to Unstop, Devfolio, HackerEarth and Reskilll when a state has no listed event

`HTML` `CSS` `JavaScript` `Vercel`

</td>
</tr>
</table>

<img src="assets/mc/biome-snow.svg" width="100%" alt=""/>

<a name="achievements"></a>
## <img src="assets/mc/block-gold.svg" width="30" alt=""/> Achievements

<div align="center">
<img src="assets/mc/toast-1.svg" width="49%" alt="Achievement unlocked. HackTrail went live: hackathon finder on Vercel"/>
<img src="assets/mc/toast-2.svg" width="49%" alt="Achievement unlocked. Attend-IQ V2 released: full-stack attendance portal"/><br/>
<img src="assets/mc/toast-3.svg" width="49%" alt="Achievement unlocked. Leakage-proof model: AegisKEV's 7 guardrails, tested"/>
<img src="assets/mc/toast-4.svg" width="49%" alt="Achievement unlocked. Hackathon build: Paytrix for a Razorpay hackathon"/><br/>
<img src="assets/mc/toast-5.svg" width="49%" alt="Achievement unlocked. Internship quest: QSkill AI/ML, Dec 2026 to Jan 2027"/>
<img src="assets/mc/toast-6.svg" width="49%" alt="Achievement unlocked. Team player: Tech Associate at Devs REC"/><br/>
</div>

<img src="assets/mc/biome-nether.svg" width="100%" alt=""/>

<a name="side-quests"></a>
## <img src="assets/mc/block-amethyst.svg" width="30" alt=""/> Side quests

| | Project | What it is | Stack |
|---|---|---|---|
| <img src="assets/mc/block-lapis.svg" width="36" alt=""/> | [SONA](https://github.com/vishweshwaranbalasundaram/SONA) | Simulation-based 6G radio access network research prototype: ML reliability predictions, link adaptation and scheduling across OFDM, MIMO and OFDMA links, with a Streamlit dashboard | `Python` `scikit-learn` `Sionna` `Streamlit` |
| <img src="assets/mc/block-redstone.svg" width="36" alt=""/> | [SafePay Guard OS](https://github.com/vishweshwaranbalasundaram/safepay-guard-os) · [live](https://vishweshwaranbalasundaram.github.io/safepay-guard-os/) | Designathon prototype that flags scam messages, fake links and QR fraud, with a rule-based assistant | `JavaScript` `Firebase` |
| <img src="assets/mc/block-tnt.svg" width="36" alt=""/> | [Ghost Escape](https://github.com/vishweshwaranbalasundaram/ghost-escape) | Pinch a pixel ghost on screen with your hand and drag it into a real 8×8 LED matrix | `MediaPipe` `Web Serial` `Arduino` |
| <img src="assets/mc/block-gold.svg" width="36" alt=""/> | [E-commerce churn prediction](https://github.com/vishweshwaranbalasundaram/ecommerce-churn-prediction) | Customer churn pipeline on the UCI Online Retail data, with a Streamlit dashboard | `Python` `scikit-learn` `Streamlit` |
| <img src="assets/mc/block-crafting.svg" width="36" alt=""/> | [QSkill AI/ML internship](https://github.com/vishweshwaranbalasundaram/QSkill-AIML-Internship) | Internship tasks: Iris classification, SMS spam detection, house price regression | `Python` `scikit-learn` |

<a name="inventory"></a>
## <img src="assets/mc/block-diamond.svg" width="30" alt=""/> Inventory

<img src="assets/mc/inventory.svg" width="100%" alt="Tech stack. Languages: Python, Java, TypeScript, JavaScript, SQL, C. ML and data: LightGBM, scikit-learn, pandas, NumPy, SHAP, Optuna, MLflow. Backend: FastAPI, Spring Boot, SQLAlchemy, JDBC, Flyway, REST. Frontend: Next.js, React, Tailwind, Streamlit. Data and ops: MySQL, PostgreSQL, Firebase, Docker, GitHub Actions, Vercel."/>

<img src="assets/mc/biome-end.svg" width="100%" alt=""/>

<a name="world"></a>
## <img src="assets/mc/block-emerald.svg" width="30" alt=""/> Contribution world

<picture>
<source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-rainbow.svg"/>
<source media="(prefers-color-scheme: light)" srcset="profile-3d-contrib/profile-green.svg"/>
<img src="profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D GitHub contribution graph"/>
</picture>

<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/vishweshwaranbalasundaram/vishweshwaranbalasundaram/output/github-contribution-grid-snake-dark.svg"/>
<source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/vishweshwaranbalasundaram/vishweshwaranbalasundaram/output/github-contribution-grid-snake.svg"/>
<img src="https://raw.githubusercontent.com/vishweshwaranbalasundaram/vishweshwaranbalasundaram/output/github-contribution-grid-snake-dark.svg" width="100%" alt="Contribution snake"/>
</picture>

<img src="assets/mc/footer.svg" width="100%" alt="Thanks for visiting my world. Come back tomorrow for a new daily quest."/>

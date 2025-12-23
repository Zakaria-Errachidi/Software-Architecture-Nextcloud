# Odoo

*Clément Cardon, Mathis Danquigny, Dylan Torok*

## Context

### What is the purpose of the software ?

Odoo is an open-source Enterprise Resource Planning (ERP) system designed to integrate all key business functions within a single, modular platform.
It offers applications for sales, accounting, project management, inventory, manufacturing, marketing, human resources, and customer relationship management (CRM).
Each application can be installed independently and extended with community-developed modules.
The software aims to provide a flexible and affordable alternative to proprietary ERP systems such as SAP or Oracle, making enterprise management accessible to small and medium-sized companies.

### What are the main technologies used ?

- Backend: Python
- Frontend: JavaScript (OWL framework), XML, QWeb templates
- Database: PostgreSQL
- Web framework: Odoo Framework (based on Werkzeug)
- Architecture: Client–server model with modular add-ons and a JSON-RPC API

(source: [Odoo GitHub Repository](https://github.com/odoo/odoo))

### Approximate number of users

According to official statements from Odoo S.A., the software is used by more than 15 million users in over 120 countries.
This number includes both Odoo Community (open-source) and Odoo Enterprise (commercial) editions, used by companies, organizations, and institutions across multiple sectors. (source: [odoo.com](https://www.odoo.com)).

### Success story

Odoo is used by companies of all sizes and sectors, from local manufacturers to international corporations.
Below are three examples illustrating its adaptability and real-world impact:

La Coiffe - A Champagne packaging company specialized in bottle caps and decorative foils.
The firm implemented Odoo to manage Sales, Accounting, Purchasing, Manufacturing, Inventory, and Maintenance within a single ERP system.
*Sources:* [Odoo Customer Page](https://www.odoo.com/fr_FR/customers/la-coiffe-6963570), [Company Website](https://www.lacoiffe.fr)

Danone Argentina - The Argentinian subsidiary of the global food company Danone adopted Odoo to streamline its regional operations and data management, following successful deployments in Colombia and Australia.
*Sources:* [Odoo Customer Page](https://www.odoo.com/fr_FR/customers/danone-argentina-3942360), [Kodershop Blog](https://kodershop.com/blog/odoo-articles-3/odoo-success-stories-how-businesses-transform-win-427)

Axians NC (New Caledonia) - The New Caledonian branch of Axians, a subsidiary of VINCI Energies, uses Odoo to handle sales, invoicing, inventory, and accounting across its local operations.
This example highlights Odoo’s flexibility and deployment capabilities even in geographically remote regions.
*Sources:* [Odoo Customer Page](https://www.odoo.com/fr_FR/customers/axians-nc-1876176), [Axians NC Odoo Instance](https://odoo.myaxians.nc/website/info)

## Stakeholders

### Who initiated the project ?

Fabien Pinckaers (Belgium) launched TinyERP in the early 2000s, which later became OpenERP, and was rebranded as Odoo in May 2014.
(source: [muchconsulting.com](https://muchconsulting.com/blog/odoo-2/odoo-story-79)).

### Who are the main current contributors ?

Odoo S.A. and a large community of open-source contributors.
(source: [github.com](https://github.com/odoo/odoo)).

### Who are the main users?

The main users include small and medium-sized enterprises (SMEs) looking for an integrated business management suite, developers who build or integrate custom modules and apps, and consultants who implement and tailor Odoo for various clients. Beyond this core group, the platform is also adopted by start-ups seeking rapid deployment and scalability, by organisations that want to replace fragmented tools or legacy systems, and even by larger firms across industries such as manufacturing, retail, services or non-profits.
(source: [muchconsulting.com](https://muchconsulting.com/blog/odoo-2/odoo-erp-market-71))

### How is organized the community? (forums, mailing list, web site, etc)

- **Overall structure.** The ecosystem is organized around **Odoo S.A.’s official channels** (website, docs, forums, GitHub) and the **Odoo Community Association (OCA)**, a non-profit that coordinates community projects and governance. ([Odoo](https://www.odoo.com/page/community), [OCA](https://odoo-community.org/page/organization))

- **Official docs & contribution workflow.** Central documentation includes contributor guides and coding guidelines; external contributors submit changes via GitHub and must sign the **Contributor License Agreement (CLA)**. ([Contributing — Odoo 19.0 documentation](https://www.odoo.com/documentation/19.0/contributing.html))

- **Code hosting & issue tracking.** Source code and bug reports are handled on GitHub (main `odoo/odoo` repo and issue tracker). Continuous integration uses **Runbot** to test branches/PRs. ([Odoo · GitHub](https://github.com/odoo), [Runbot](https://runbot.odoo.com))

- **Community Q&A.** Day-to-day support happens on the **Odoo Help Forum** (searchable Q&A, tips, and how-tos). ([Odoo Forum](https://www.odoo.com/forum))

- **Translations.** Localization is community-driven on **translate.odoo.com** (Weblate), with contribution instructions in the project wiki. The OCA runs its own Weblate for OCA addons. ([Odoo Translations](https://translate.odoo.com/languages/))

- **OCA governance & channels.** The OCA organizes work in **PSC teams (Project Steering Committees)**, hosts hundreds of addon repositories on GitHub, and maintains public **mailing lists** for contributors. It also offers a community app store/catalog. Real-time chat happens on **Discord/Matrix** (linked from OCA’s site). ([Odoo Community Association](https://odoo-community.org/page/organization))

- **Events.** The community meets at **Odoo Experience** (talks, trainings, networking) and **OCA Days** (code sprints, talks, contributor meetups). ([Odoo Experience 2025](https://www.odoo.com/event/odoo-experience-2025-6601/page/oxp25-introduction))

## Evolution of the project

### Timeline (highlights)

- **2005 — TinyERP.** Initial public releases of the project in Belgium as TinyERP. ([Wikipedia](https://en.wikipedia.org/wiki/Odoo))
- **2008–2009 — OpenERP.** The project is renamed **OpenERP**; the 5.0 generation follows soon after, marking a broader functional scope and web client maturity. ([Wikipedia](https://en.wikipedia.org/wiki/Odoo), [Historical timeline PDF](https://www.guillaumeriviere.name/efrei/2016/cours_openerp_v5-print.pdf))
- **2014 — Odoo.** Rebranding from OpenERP to **Odoo** to reflect expansion beyond ERP (CMS, e-commerce, POS, website builder). ([Odoo press release](https://www.odoo.com/page/press-release-2014))
- **2015 — Odoo 9 & open-core model.** Introduction of **Enterprise** alongside **Community** (LGPL), formalizing an open-core business model. ([Odoo blog](https://www.odoo.com/blog/odoo-news-5/odoo-community-enterprise-532), [OCA licensing note](https://odoo-community.org/blog/news-updates-1/oca-odoo-meeting-on-licenses-21))
- **2019 — Odoo 13.** Major performance jump; Odoo announces “five times faster than v12” in real-life cases. ([Odoo 13 blog](https://www.odoo.com/blog/odoo-news-5/meet-odoo-13-562), [Release notes](https://www.odoo.com/odoo-13-release-notes))
- **2025 — Odoo 19.** New major version unveiled at **Odoo Experience 2025**, with new apps and platform features (e.g., AI, Equity, ESG). ([Odoo 19 release notes](https://www.odoo.com/odoo-19-release-notes), [Odoo Experience 2025](https://www.odoo.com/event/odoo-experience-2025-6601/page/oxp25-introduction))

**Maintenance policy.** Odoo provides bug-fix support for the **last three major versions**. ([Supported versions](https://www.odoo.com/documentation/19.0/fr/administration/supported_versions.html))

### Evolution of the source code

According to OpenHub, the Odoo project has logged 176 560 commits by 3 929 contributors, representing about 1 937 355 lines of code. (source: [OpenHub](https://openhub.net/p/odoo))  
The project is described as a “mature codebase maintained by a very large development team” albeit with “decreasing Y-O-Y commits”. (source: [OpenHub](https://openhub.net/p/odoo))  
On the official GitHub repository, there are 195 490 commits, 47.2 k stars, 30.4 k forks, and more than 2 300 contributors. (source: [Odoo GitHub Repository](https://github.com/odoo/odoo))  
Programming‐language breakdown on the main repo: ~50.8 % Python, ~44.9 % JavaScript (plus small percentages SCSS, CSS, HTML) (source: [Odoo GitHub Repository](https://github.com/odoo/odoo))  
The project maintains a multi‐branch strategy where each major version of Odoo has its own branch (e.g., “15.0”, “16.0”, “17.0”, “19.0”).  
The contribution guidelines indicate tags in commit messages for [FIX], [ADD], [REF], [PERF], etc. (source: [Odoo](https://www.odoo.com/documentation/18.0/contributing/development/git_guidelines.html))  
The broader ecosystem, via the Odoo Community Association (OCA) which maintains community modules, shows on OpenHub ~162 155 commits by ~2 457 contributors (~4.3 M lines of code) for their aggregated modules. (source: [OpenHub](https://openhub.net/p/oca))  

### Main technical changes over time

From a technical perspective, Odoo has evolved from a monolithic client–server ERP into a modern, web-centric platform with a stable core architecture (PostgreSQL + Python backend, web client + QWeb templates on the frontend) but several deep refactorings over time.

- **Odoo 8: new ORM “new API” and modern web stack.** Version 8 introduced the “new API” for the ORM, with recordsets, decorators and a more Pythonic, object-oriented programming model, while remaining backward-compatible with the old API. ([ORM API](https://odoo-master.readthedocs.io/en/master/reference/orm.html))
- **Odoo 9–10: framework refactoring and new technical modules.** The framework refactoring started in v8 continued in v9 and v10, with a more modular web client and new technical building blocks. ([Odoo-8-release-notes](https://www.odoo.com/fr_FR/blog/actualites-dodoo-5/odoo-8-release-notes-186))
- **Transition to Python 3 and modernization of the backend.** Historically, Odoo versions up to 10 ran on Python 2.x, but Odoo 11 is documented as the first LTS release to introduce Python 3 compatibility and to drop official support for Python 2 in the long term. With Odoo 12, the official installation documentation explicitly requires Python 3.5+ for source installs. ([Open-odoo.ru](https://doc.open-odoo.ru/developer/11.0/en/python3.html))
- **Odoo 14–15: adoption of OWL and a new web client architecture.** Starting with Odoo 14, Odoo introduced OWL (Odoo Web Library), a TypeScript-based component framework inspired by React and Vue, intended to become the basis of the web client. ([Odoo owl](https://github.com/odoo/owl))
- **Performance and scalability improvements.** Odoo 13 is officially presented as “five times faster than v12 in real-life use cases”, thanks to work on the ORM, caching and overall performance. ([Odoo blog](https://www.odoo.com/fr_FR/blog/actualites-dodoo-5/meet-odoo-13-562))

### Main functional changes over time

Functionally, Odoo has grown from a classical ERP (accounting, sales, inventory) into a very broad suite of business applications (website, e-commerce, HR, marketing, etc.). The main milestones can be summarized by major versions:

- **Odoo 8 (2014): from ERP to “all-in-one” business suite.** The Odoo 8 release notes highlight a new website builder and CMS, integrated eCommerce, Point of Sale, marketing apps, a new warehouse management system and BI improvements, in addition to general usability and productivity enhancements. ([Odoo blog](https://www.odoo.com/fr_FR/blog/actualites-dodoo-5/odoo-8-release-notes-186))
- **Odoo 9 (2015): accounting overhaul.** For v9, Odoo announced a complete review of accounting modules and localizations, with a new roadmap for country-specific accounting features. ([Odoo event](https://www.odoo.com/fr_FR/event/opendays-2014-5/track/detailed-roadmap-of-accounting-new-modules-and-improvements-for-version-9-88))
- **Odoo 10 (2016): new apps (Studio, Helpdesk, PLM, Maintenance, Quality).** Odoo 10 introduced several major applications: Odoo Studio (no-code customization), Helpdesk, Maintenance for MRP, Product Lifecycle Management and Quality Management, plus an official mobile app. ([bistasolutions](https://www.bistasolutions.com/resources/blogs/odoo-10-explore-the-changes-2/))
- **Odoo 11–13 (2017–2019): usability focus and expansion into HR/employee tools.** Odoo 11 focused heavily on usability and performance: the release notes mention backend operations being 2–3× faster, improved accounting UI, and new user experience features such as global keyboard shortcuts and global search. With Odoo 13, the suite expanded strongly into HR and employee-centric apps: Planning, Lunch, Approvals, eLearning, Time Off, plus a very large number of improvements in Accounting and other apps. ([Odoo blog](https://www.odoo.com/fr_FR/odoo-11-release-notes), [erpgap](https://www.erpgap.com/blog/odoo-13-top-new-features/))
- **Odoo 15–19 (2021–2025): mature website/eCommerce and new compliance/AI apps.** In recent versions, Odoo has refined the Website/eCommerce experience. ([Odoo](https://www.odoo.com/fr_FR/odoo-15-release-notes))
- **Odoo 19 (2025).** introduces entirely new applications, notably AI, Equity (shareholder and cap table management), and ESG (environmental, social and governance tracking). ([Odoo](https://www.odoo.com/fr_FR/odoo-19-release-notes))

## Development process

### How long is the development cycle between releases? Can the project dev process be considered as agile? Why?

- The development cycle of Odoo clearly operates on several layers. Officially, Odoo states that it supports the last three major versions and publishes intermediate "Online versions" every two months for SaaS-hosted databases, which already indicates a very regular pace of functional updates. The Upgrade documentation explains that minor versions are "generally released every two months" and that users should upgrade regularly to remain on a supported version.
For on-premise installations, the Bugfix updates page specifies that the installers for each version are updated daily and include the latest security fixes, which corresponds to a continuous flow of patches. External analyses (for example from Much Consulting) explicitly describe Odoo's release model as "one major version per year, with minor versions 18.1, 18.2, etc. in between", which matches what is observed in practice (v16 in 2022, v17 in 2023, v18 in 2024, v19 in 2025). In short: ~1 major version per year, minor/Online versions roughly every 2 months, and daily bugfix updates on supported branches.
([Supported versions](https://www.odoo.com/documentation/19.0/administration/supported_versions.html), [Supported versions](https://www.odoo.com/documentation/13.0/fr/administration/maintain/supported_versions.html), [Upgrade](https://www.odoo.com/documentation/19.0/administration/upgrade.html), [Bugfix updates](https://www.odoo.com/documentation/19.0/administration/on_premise/update.html), [Muchconsulting](https://muchconsulting.com/blog/odoo-2/minor-odoo-releases-89), [Muchconsulting](https://muchconsulting.com/blog/odoo-2/odoo-evolution-101))

- Odoo does not publicly say "we use Scrum with X-week sprints", so we cannot officially label the internal methodology, but everything that is documented points toward an agile and DevOps-oriented process. First, the incremental delivery rhythm (one major version per year, minor/Online versions roughly every two months, and daily bugfixes) shows that Odoo delivers value continuously rather than through rare "big bang" releases. Then, the Contributing page describes a GitHub-based workflow with branches and pull requests to fix bugs or add features, supported by dedicated Git guidelines this is typical of modern agile teams.
On the quality side, the testing documentation explains that most tests are executed automatically on Runbot every time a commit is pushed to GitHub, and Odoo\.sh is presented as a continuous integration platform tightly integrated with GitHub, using a dedicated Runbot instance to run tests and validate branches. All of this aligns closely with agile principles: short iterations, continuous integration, fast feedback loops, and collaboration through version control and code review. It is therefore reasonable to say that Odoo’s development process is agile in practice, even if the exact internal framework (Scrum, Kanban, etc.) is not publicly detailed.
([Supported versions](https://www.odoo.com/documentation/19.0/administration/supported_versions.html), [Upgrade](https://www.odoo.com/documentation/19.0/administration/upgrade.html), [Contributing Odoo 19](https://www.odoo.com/documentation/19.0/contributing.html), [Contributing Odoo 18](https://www.odoo.com/documentation/18.0/fr/contributing.html), [Git guidelines](https://www.odoo.com/documentation/19.0/contributing/development/git_guidelines.html),
[Safeguard your code with unit tests](https://www.odoo.com/documentation/19.0/developer/tutorials/unit_tests.html), [Testing Odoo](https://www.odoo.com/documentation/19.0/developer/reference/backend/testing.html), [Odoo.sh](https://www.odoo.com/fr_FR/event/odoosh-everything-you-need-to-know-about-odoos-continuous-integration-platform-5282/))

### Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc)

- Odoo does provide intermediate development versions, but not in the form of traditional public beta releases or release candidates. Instead, the development workflow relies on continuously updated branches and automated build systems.
The master branch and the SaaS branches (e.g., saas-18.x, saas-19.x) are updated frequently and serve as the main sources of pre-release testing.
These branches are automatically built and tested through platforms such as Runbot and Odoo.sh, which generate development builds and run extensive unit and integration tests on every commit. Although these builds are accessible to developers and partners for experimentation, Odoo does not generally publish labeled “beta” or “RC” versions for the wider public. In practice, intermediate snapshots and daily builds function as the project’s testing versions, enabling early validation long before the annual major release. ([Builds documentation](https://www.odoo.com/documentation/18.0/administration/odoo_sh/getting_started/builds.html), [Odoo build](https://odoo.build/revisions.html), [GitHub Gist](https://gist.github.com/mao-odoo/42d381faa4790f239de0f676868b9e1b))

### Who decides what's in a release?

- The content of each Odoo release is primarily decided by Odoo S.A., the company behind the project.
While the community contributes bug fixes, modules, and improvements through GitHub, the overall product direction, feature roadmap, and priorities are defined internally by Odoo’s product and engineering teams.
According to official statements, Odoo follows an incremental development approach without a long-term, fixed roadmap, allowing the company to plan only a few months ahead and deliver features rapidly.
Community feedback, partner input, and customer needs influence decisions, but there is no formal governance mechanism in which the community collectively votes on features. As a result, Odoo S.A. maintains full control over what enters a release, ensuring consistency across its annual version cycles and SaaS updates. ([Odoo blog](https://www.odoo.com/fr_FR/forum/aide-1/what-is-the-roadmap-for-odoo-18-what-is-the-plan-for-future-versions-of-odoo-in-the-next-5-years-252987), [Le Filament blog](https://blog.le-filament.com/posts/migration-odoo))

### Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

- **Yes — a CLA is mandatory.** To contribute to Odoo repositories, you must sign the **Odoo Contributor License Agreement (CLA)**. The requirement and procedure are documented in the official docs and the GitHub workflow. ([Contributor License Agreement — Odoo 19](https://www.odoo.com/documentation/19.0/legal/cla.html), [Contributing guide](https://www.odoo.com/documentation/19.0/contributing/development.html), [Sign-CLA (GitHub)](https://github.com/odoo/odoo/wiki/Sign-CLA))

- **ICLA & CCLA.** Odoo provides two variants: **Individual CLA (ICLA)** and **Corporate CLA (CCLA)**, depending on whether you contribute personally or on behalf of an organization. (PDFs: [ICLA](https://www.odoo.com/files/legal/Odoo-ICLA-v1.0.pdf), [CCLA](https://www.odoo.com/files/legal/Odoo-CCLA-v1.0.pdf))

- **How you sign.** The CLA is signed via a pull request that adds your CLA signature file to the appropriate branch; the PR then shows a CLA check/status. ([Sign-CLA (GitHub)](https://github.com/odoo/odoo/wiki/Sign-CLA))

- **Who manages IP rights.** You **retain copyright** to your contributions, but by signing the CLA you grant Odoo’s **Project Leads (Odoo S.A.)** a broad copyright and patent **license to use, distribute and relicense** your contributions as part of Odoo (e.g., Community and Enterprise). This effectively centralizes IP management with Odoo S.A., while preserving your authorship. (See clause 1–4 in the [ICLA](https://www.odoo.com/files/legal/Odoo-ICLA-v1.0.pdf) / [CCLA](https://www.odoo.com/files/legal/Odoo-CCLA-v1.0.pdf))

- **Note about OCA.** If you contribute to **OCA** (community addons under the Odoo Community Association), the **OCA has its own CLA and governance**, separate from Odoo S.A. ([OCA CLA overview](https://odoo-community.org/about/cla))

## Contributing to the software

In order to evaluate the feasibility of contributing to Odoo, the official GitHub issue tracker of the project was examined, with a particular focus on issues that could reasonably be addressed by external contributors.

The analysis shows that Odoo does not provide labels such as *“good first issue”* or *“easy issue”* to guide newcomers. Instead, issues are primarily categorized by **functional domain** (accounting, stock, ORM, web client, etc.) and by **target version** (e.g. 16.0, 17.0, 19.0), rather than by estimated difficulty or contributor experience level. As a result, identifying a suitable entry point for contribution is not straightforward.

Several open issues were identified as representative examples of the type of problems reported in the Odoo core project:

- **Issue #187142** – cache invalidation problem related to record rules  
  (source: [GitHub issue #187142](https://github.com/odoo/odoo/issues/187142))

- **Issue #154389** – limitation regarding the translation of analytical percentage fields  
  (source: [GitHub issue #154389](https://github.com/odoo/odoo/issues/154389))

- **Issue #104202** – undocumented behavior of the `@api.depends` decorator in the ORM  
  (source: [GitHub issue #104202](https://github.com/odoo/odoo/issues/104202))

These examples illustrate that most issues concern deep technical aspects of the framework or business logic and require a strong understanding of Odoo’s internal architecture. None of them can be considered trivial fixes.

An attempt was also made to identify potential contributions through translation, as this is often a common and accessible entry point in open source projects. However, Odoo translations are not managed through GitHub. They are handled on a dedicated platform, **translate.odoo.com**, which relies on a separate workflow and does not involve pull requests to the main repositories.  
(source: [Odoo Translations](https://translate.odoo.com/languages/), [Odoo documentation – Translations](https://www.odoo.com/documentation/19.0/developer/reference/translations.html))

Overall, this exploration shows that, although Odoo is open source, its contribution process is relatively hermetic for newcomers. The combination of a large and complex codebase, centralized governance by Odoo S.A., mandatory CLA requirements, and specialized contribution channels makes direct contribution to the core project difficult without long-term involvement. This situation reflects the reality of many industrial-scale open source projects, where openness of the source code does not necessarily imply ease of contribution.

## Conclusion

From our analysis, Odoo appears to be both a highly mature piece of software and a good example of what a modern open-source ERP can be. Its functional coverage is impressive: starting from a relatively classic ERP core (sales, accounting, inventory, manufacturing), the platform has gradually expanded into website, e-commerce, marketing, HR, and now AI, ESG, and equity management.
Everything stays coherent thanks to a modular approach: each application is a module that can be enabled or not, and all of them plug into a common foundation (data models, security, workflows).
From this point of view, the functional design is generally well thought out and makes Odoo particularly attractive for SMEs that want an "all-in-one" solution instead of stitching together multiple specialized tools.

On the technical and architectural side, the evolution is also interesting: migration to Python 3, progressive refactoring of the web client, adoption of OWL, performance improvements (notably from v13 onwards), and a yearly release cadence with support for the last three versions.
We clearly see a project that tries to stay modern without completely breaking its foundations, which is a difficult balance for an ERP of this size. In return, the codebase is very large, sometimes complex, and the open-core model (Community/Enterprise split, strong central governance by Odoo S.A.) creates a clear boundary between the open core and more advanced features.
Overall, Odoo remains a striking example of an industrial open-source ERP: powerful, constantly evolving, but with a level of complexity and centralization that reminds us we are dealing with a business product first and foremost.

In addition, the contribution experience highlights an important aspect of Odoo’s open-source model. While the project is publicly available and well documented, its size, architectural complexity, and centralized governance significantly raise the barrier to entry for external contributors. As a result, contributing to the core codebase cannot be considered straightforward, especially for newcomers. This reflects a trade-off in which architectural maturity and industrial scale favor robustness and long-term stability over broad participatory openness.

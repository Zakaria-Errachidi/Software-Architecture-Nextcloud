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

- **Timeline (highlights)**
    - **2005 — TinyERP.** Initial public releases of the project in Belgium as TinyERP. ([Wikipedia](https://en.wikipedia.org/wiki/Odoo))
    - **2008–2009 — OpenERP.** The project is renamed **OpenERP**; the 5.0 generation follows soon after, marking a broader functional scope and web client maturity. ([Wikipedia](https://en.wikipedia.org/wiki/Odoo), [Historical timeline PDF](https://www.guillaumeriviere.name/efrei/2016/cours_openerp_v5-print.pdf))
    - **2014 — Odoo.** Rebranding from OpenERP to **Odoo** to reflect expansion beyond ERP (CMS, e-commerce, POS, website builder). ([Odoo press release](https://www.odoo.com/page/press-release-2014))
    - **2015 — Odoo 9 & open-core model.** Introduction of **Enterprise** alongside **Community** (LGPL), formalizing an open-core business model. ([Odoo blog](https://www.odoo.com/blog/odoo-news-5/odoo-community-enterprise-532), [OCA licensing note](https://odoo-community.org/blog/news-updates-1/oca-odoo-meeting-on-licenses-21))
    - **2019 — Odoo 13.** Major performance jump; Odoo announces “five times faster than v12” in real-life cases. ([Odoo 13 blog](https://www.odoo.com/blog/odoo-news-5/meet-odoo-13-562), [Release notes](https://www.odoo.com/odoo-13-release-notes))
    - **2025 — Odoo 19.** New major version unveiled at **Odoo Experience 2025**, with new apps and platform features (e.g., AI, Equity, ESG). ([Odoo 19 release notes](https://www.odoo.com/odoo-19-release-notes), [Odoo Experience 2025](https://www.odoo.com/event/odoo-experience-2025-6601/page/oxp25-introduction))

- **Maintenance policy**
    - Odoo provides bug-fix support for the **last three major versions**. ([Supported versions](https://www.odoo.com/documentation/19.0/fr/administration/supported_versions.html))


- Evolution of the source code (using sites like [openhub](https://www.openhub.net))
- Main technical changes over time
- Main functional changes over time

## Development process

*The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site.*

- How long is the development cycle between releases? Can the project dev process be considered as agile? Why?
- Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc).
- Who decides what's in a release?
- Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

## Contributing to the software

*There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here.*

*This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation.*

## Conclusion

*Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?*

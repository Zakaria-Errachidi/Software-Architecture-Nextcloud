# Software name -Nextcloud

> This work assumes that the open source software is also
> openly developed, which means that the software under development,
> the current issues, ideally the road map, are available to anybody
> interested (so the project is hosted on a platform such as github or gitlab).

_name of the students working on that analysis._
Manal Elmoundif
Abderrahmane Guemmar
Zakaria Errachidi
Youness HAMROUD

---

## Context

- What is the purpose of the software?

Nextcloud’s purpose is to provide a self-hosted cloud platform that allows individuals and organizations to store, share, and collaborate on files securely — while keeping full control over their data.

In simpler terms:
It’s an open-source alternative to Google Drive, Dropbox, or Microsoft OneDrive that you can host on your own server.

With Nextcloud, you can:

Synchronize and share files between devices

Collaborate on documents, calendars, and contacts

Use built-in apps for chat, video calls, and office work

Ensure privacy, security, and data sovereignty (your data stays on your own infrastructure)

### Main Technologies

#### Core Stack

- **Language (backend)**: PHP ≥ 8.x
- **Framework style**: MVC-ish, Symfony components (routing, HTTP, config)
- **Web server**: Apache (mod_php) **or** Nginx + PHP‑FPM
- **Database**: MariaDB / MySQL / PostgreSQL / SQLite
- **Frontend**: JavaScript (ES6+), **Vue.js** components
- **Protocols**: WebDAV (files), CalDAV (calendar), CardDAV (contacts)
- **Storage**: Local FS **or** External (S3-compatible, FTP, Google Drive, etc.)

#### Key Services & Tools

- **Caching & locking**: Redis (recommended) or Memcached
- **Background jobs**: Cron / systemd timers
- **Crypto**: OpenSSL, (encryption; HTTPS/TLS)
- **Build tooling**: Composer (PHP), npm + webpack (JS/CSS)
- **Search** (optional): Full‑text search apps (e.g., Elasticsearch/Solr backends)

#### Apps & Integrations (Examples)

- **Nextcloud Talk**: WebRTC (audio/video/chat)
- **Nextcloud Office**: OnlyOffice or Collabora Online
- **Mail / Calendar / Contacts**: IMAP, CalDAV, CardDAV
- **Flow**: Automation & rules engine
- **External Storage**: S3, SMB, etc.

#### Deployment Options

- **Docker** (official images)
- **Snap** (Ubuntu)
- **Manual LAMP**

#### Performance Tips

- Use **Redis** for locking + cache
- Enable **OPcache** in PHP
- Put data dir on fast storage; offload big files to **S3** via External Storage
- Set **cron** (not AJAX) for background jobs

#### Security Basics

- Force **HTTPS**
- Keep **PHP/web server** updated
- Restrict file permissions (no web‑write in app code)
- Use **strong DB creds**, app passwords, 2FA

- Approximate number of users (if possible)

## Approximate Number of Nextcloud Users

Nextcloud does not publish an exact, up-to-date number of total users, mainly because many instances are **self-hosted**. However, several sources allow us to estimate a reasonable range.

### Available Data

- **2018**: over **20 million users** across tens of thousands of servers.  
  _([Source: Nextcloud Blog, 2018](https://nextcloud.com/blog/nextcloud-grew-customer-base-7x-added-over-6-6-million-lines-of-code-and-doubled-its-team-in-2017/))_

- **2020–2021**: Nextcloud announced that its user base “grew more than 10-fold in a single year” due to several deployments with millions of users each.  
  _([Source: Nextcloud Blog, 2021](https://nextcloud.com/fr/blog/nextcloud-keeps-growth-up-with-75-more-revenue-and-10x-userbase/))_

- **August 2022**: more than **22 million users** reported by third-party sources.  
  _([Source: CanWork Cloud](https://canwork.cloud/faq-items/over-22-million-users-already-using-nextcloud/))_

- **2024**: approximately **400,000–500,000 Nextcloud servers** online worldwide.  
  _([Source: Nextcloud Blog, 2024](https://nextcloud.com/blog/nextcloud-2024-wrap-up/))_

### Global Estimate and Key Takeaways

Combining these data points, Nextcloud likely has **between 20 and 30 million users** worldwide, distributed across hundreds of thousands of instances (self-hosted and enterprise). Its decentralized model makes precise statistics hard to determine, but available figures indicate continuous growth since 2018. Today, Nextcloud is one of the **most widely used open-source solutions** for online storage and collaboration.

- Success story: one particularly successful use of the software
- **Source**: [MagentaCLOUD migration to Nextcloud](https://nextcloud.com/blog/case_studies/magentacloud-migration-to-nextcloud/)

Nextcloud a connu une **success story remarquable** avec **Deutsche Telekom**.  
L'opérateur allemand a adopté la plateforme Nextcloud pour proposer à ses clients une **solution de cloud souverain et sécurisée**, hébergée en Allemagne, sous le nom **MagentaCLOUD**.

Ce partenariat a permis à Deutsche Telekom de **remplacer les services américains** (comme Dropbox ou Google Drive) par une **alternative européenne conforme au RGPD**, garantissant la **confidentialité** et la **maîtrise totale des données**.

Aujourd'hui, **plus de 2 millions d'utilisateurs** profitent de cette infrastructure Nextcloud, intégrée et opérée par Deutsche Telekom.

---

## Stakeholders

- Who initiated the project?
- Who are the main current contributors?
- Who are the main users?
- How is organized the community? (forums, mailing list, web site, etc)

---

## Evolution of the project

- Project timeline (with key dates)
- Evolution of the source code (using sites like [openhub](https://www.openhub.net))
- Main technical changes over time
- Main functional changes over time

---

## Development process

_The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site._

- How long is the development cycle between releases? Can the project dev process be considered as agile? Why?
- Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc).
- Who decides what's in a release?
- Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

---

## Contributing to the software

_There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here._

_This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation._

---

## Conclusion

_Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?_

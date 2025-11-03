# Software name

> This work assumes that the open source software is also
> openly developed, which means that the software under development,
> the current issues, ideally the road map, are available to anybody
> interested (so the project is hosted on a platform such as github or gitlab).

_name of the students working on that analysis._

## Context

- What is the purpose of the software?
- What are the main technologies used?

# Nextcloud – Main Technologies

## Core Stack

- **Language (backend)**: PHP ≥ 8.x
- **Framework style**: MVC-ish, Symfony components (routing, HTTP, config)
- **Web server**: Apache (mod_php) **or** Nginx + PHP‑FPM
- **Database**: MariaDB / MySQL / PostgreSQL / SQLite
- **Frontend**: JavaScript (ES6+), **Vue.js** components
- **Protocols**: WebDAV (files), CalDAV (calendar), CardDAV (contacts)
- **Storage**: Local FS **or** External (S3-compatible, SMB/CIFS, FTP, Google Drive, etc.)

## Key Services & Tools

- **Caching & locking**: Redis (recommended) or Memcached
- **Background jobs**: Cron / systemd timers
- **Crypto**: OpenSSL, libsodium (encryption; HTTPS/TLS)
- **Build tooling**: Composer (PHP), npm + webpack (JS/CSS)
- **Search** (optional): Full‑text search apps (e.g., Elasticsearch/Solr backends)

## Apps & Integrations (Examples)

- **Nextcloud Talk**: WebRTC (audio/video/chat)
- **Nextcloud Office**: OnlyOffice or Collabora Online
- **Mail / Calendar / Contacts**: IMAP, CalDAV, CardDAV
- **Flow**: Automation & rules engine
- **External Storage**: S3, SMB, etc.

## Deployment Options

- **Docker** (official images)
- **Snap** (Ubuntu)
- **Manual LAMP/LEMP**
- **Kubernetes** (Helm charts) for scale

## Performance Tips

- Use **Redis** for locking + cache
- Enable **OPcache** in PHP
- Put data dir on fast storage; offload big files to **S3** via External Storage
- Set **cron** (not AJAX) for background jobs

## Security Basics

- Force **HTTPS** (HSTS)
- Keep **PHP/web server** updated
- Restrict file permissions (no web‑write in app code)
- Use **strong DB creds**, app passwords, 2FA

## Stakeholders

- Who initiated the project?
- Who are the main current contributors?
- Who are the main users?
- How is organized the community? (forums, mailing list, web site, etc)

## Evolution of the project

- Project timeline (with key dates)
- Evolution of the source code (using sites like [openhub](https://www.openhub.net))
- Main technical changes over time
- Main functional changes over time

## Development process

_The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site._

- How long is the development cycle between releases? Can the project dev process be considered as agile? Why?
- Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc).
- Who decides what's in a release?
- Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

## Contributing to the software

_There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here._

_This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation._

## Conclusion

_Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?_

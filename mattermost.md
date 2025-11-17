# Software name

*name of the students working on that analysis.*

## Context

### What is the purpose of the software?

Mattermost is an open-source collaboration platform designed for teams that need secure, reliable, and mission-critical communication. It brings together messaging, file sharing, and workflow tools in one place, helping teams stay organized and focused. What makes Mattermost stand out is its flexibility and full control unlike traditional platforms such as Slack or Teams, it can be fully customized and self-hosted. This means organizations can integrate their own tools, build custom apps, and keep their data entirely on-premises for maximum privacy. Security is at the heart of Mattermost. It’s trusted by highly sensitive organizations, including the U.S. Navy and companies in regulated industries, because of its strong encryption, compliance features, and private cloud options. Beyond chat, it also supports audio calls, runbooks, and DevSecOps integrations to streamline CI/CD workflows, cybersecurity operations, and IT incident responses. In short, Mattermost is more than just a chat app, it’s a secure and adaptable communication hub built for serious work. It helps teams coordinate efficiently, protect their information, and stay resilient even in demanding or sensitive environments.

sources: https://mattermost.com/platform-overview/

- What are the main technologies used?
- Approximate number of users (if possible)
- Success story: one particularly successful use of the software

## Stakeholders

### Who initiated the project?

Mattermost was initiated in 2011 by SpinPunch, an online gaming studio founded by Ian Tien. At that time, the team was using an HTML5 game engine and had developed an internal messaging tool to communicate during game development. Facing limitations with existing solutions, they decided to repurpose and improve their own internal messaging tool. In 2015, Ian Tien and his team transformed this tool into a full open-source project, giving birth Mattermost, a team communication platform designed as an open-source alternative to Slack.
Sources: [https://mattermost.com/open-source/](https://mattermost.com/open-source/)

- Who are the main current contributors?
- Who are the main users?
- How is organized the community? (forums, mailing list, web site, etc)

## Evolution of the project

- Project timeline (with key dates)
- Evolution of the source code (using sites like [openhub](https://www.openhub.net))
- Main technical changes over time

### Main functional changes over time

Mattermost introduced several functional changes between versions 11.0 and 11.1, including UI improvements, administration features, integration enhancements, removals and bug fixes.

User interface

- Added pop-out thread windows in the Desktop App
- Desktop app version now shown and copyable
- Updated pre-packaged plugins (GitHub, GitLab, Jira, Boards, Calls, MS Teams)
- Removed MS Teams Sync plugin
- French language support downgraded (Beta → Alpha)

Administration

- Admins can now edit user attributes in the System Console
- Added advanced attribute-based access control options
- Updated SAML signature to SHA256; added FIPS-compliant images

Intégrations and dialogs

- Added Date and DateTime dialog types
- Improved interactive dialogs (dynamic refresh, multi-select, forms)
- New plugin hook: EmailNotificationWillBeSent

Functional deprecations and removals

- Playbooks v1, Bleve Search, and MySQL support removed
- GitLab SSO removed from Team Edition
- Deprecated mmctl commands removed
- Archived channels always visible; related setting removed

Bug fixes

- Fixed messaging permissions between users without shared teams
- Fixed unnecessary email verification for SAML/LDAP users
- Fixed thread view crashes and Elasticsearch issues for new users

Sources: [mattermost site web](https://docs.mattermost.com/product-overview/mattermost-v11-changelog.html)

## Development process

*The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site.*

* How long is the development cycle between releases? Can the project dev process be considered as agile? Why?
* Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc).
* Who decides what's in a release?
* Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

## Contributing to the software

*There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here.*

*This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation.*

## Conclusion

*Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?*

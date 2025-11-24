# Mattermost

*LEPETZ Thimothée, LEVRAULT Léa, ADJADA Obine, JOAO Ethan*

## Context

### What is the purpose of the software?

Mattermost is an open-source collaboration platform designed for teams that need secure, reliable, and mission-critical communication. It brings together messaging, file sharing, and workflow tools in one place, helping teams stay organized and focused. What makes Mattermost stand out is its flexibility and full control unlike traditional platforms such as Slack or Teams, it can be fully customized and self-hosted. This means organizations can integrate their own tools, build custom apps, and keep their data entirely on-premises for maximum privacy. Security is at the heart of Mattermost.
It’s trusted by highly sensitive organizations, including the U.S. Navy and companies in regulated industries, because of its strong encryption, compliance features, and private cloud options. Beyond chat, it also supports audio calls, runbooks, and DevSecOps integrations to streamline CI/CD workflows, cybersecurity operations, and IT incident responses. In short, Mattermost is more than just a chat app, it’s a secure and adaptable communication hub built for serious work. It helps teams coordinate efficiently, protect their information, and stay resilient even in demanding or sensitive environments.

Sources: [https://mattermost.com/platform-overview/](https://mattermost.com/platform-overview/)

- What are the main technologies used?
- Approximate number of users (if possible)
- Success story: one particularly successful use of the software

### What are the main technologies used?

- Backend: Written in [Go](https://go.dev/), providing high performance and concurrent processing
- Frontend: [React](https://react.dev/)-based web application
- Desktop Apps: built with [Electron](https://www.electronjs.org/)
- Mobile Apps: [React Native](https://reactnative.dev/)
- Database: [PostgreSQL](https://www.postgresql.org/) for primary data storage
- Search: [Elasticsearch](https://www.elastic.co/elasticsearch/) (optional) for advanced search capabilities
- File Storage: Local filesystem or cloud storage ([S3](https://aws.amazon.com/s3/), [MinIO](https://min.io/)) for media and attachments
- Caching: Built-in support for [Redis](https://redis.io/) for enhanced performance
- Source : [Mattermost Documentation website](https://docs.mattermost.com/deployment-guide/server/server-deployment-planning.html)

### Approximate number of users (if possible)

- Mattermost is used by over 800 organizations all around the world.
Amidst those organizations, some are well renowned, such as
[NASA](https://www.nasa.gov/),[Samsoung](https://www.samsung.com/),
[Bosch](https://www.bosch.fr/) or even the
[U.S. Air Force](https://www.airforce.com/).
- Unfortunately, no precise number of users is available on the net, since
each organization using Mattermost is not particularly willing to
communicate the number of employees regularly using Mattermost.
Furthermore, some organizations may use Mattermost internally without
informing the company responsible for the software's development and
its commercial use.
- Sources : [Mattermost's official website](https://mattermost.com/customers/)

### Success story: one particularly successful use of the software

**USAF improves mission information availability by 4x with mattermost**

From feature tickets to flight plans, information sharing is an essential part of daily operations across the U.S. Department of Defense. But with a highly distributed team and heavy compliance and security demands, sharing communication and documents can become a significant challenge. After using the free Community version of Mattermost for a year and receiving positive feedback from users, Platform One upgraded to Mattermost Enterprise to help support a large-scale modernization of communication and collaboration across the Department.

Mattermost was perfect for that because of it's high availability and scalability, mattermost being open source was also a big plus since they can inspect source code, evaluate security risks, and adapt solutions to meet the DoD’s strict compliance requirements.
Sources : [Mattermost's page about the U.S. DoD](https://mattermost.com/customers/us-department-of-defense/)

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

Sources: [Mattermost's official website](https://mattermost.com/open-source/)

### Who are the main current contributors?

According to the public contribution stats on the official Mattermost GitHub organization, the main current contributors are overwhelmingly engineers employed by Mattermost Inc. The top committers in the last 12 months (commits, PRs, reviews) are almost exclusively members of the core product engineering team at Mattermost Inc. (i.e. people who appear in GitHub with “@mattermost.com” addresses). \
Individual external volunteers continue to exist but they represent a small minority of code volume compared to the internal team. This confirms that the center of contribution today is the company behind the project itself, Mattermost Inc., who maintain the bulk of development, code review and release engineering.

Source : [Mattermost GitHub](https://github.com/mattermost/mattermost)

### Who are the main users?

Statistically the companies that use Mattermost more are in the Information Technology and Services industry (27%) or in the Computer Software industry (16%), have between 50 and 200 employees (22%) followed by companies who have between 10 and 50 employees and companies who have more than 10000 (both at 16%), most of them have between 10 and 50 million dollars or between 1 and 10 million dollars in revenue (both 21%) and not so far behind are companies who have more than 1 billions in revenues (20%) they are mostly based, and by a large margin, in the USA (38%) and the second country they are most based in is France (11%).

Source : [enlyft](https://enlyft.com/tech/products/mattermost)

### How is organized the community? (forums, mailing list, web site, etc)

Mattermost's community is organized around several tools.
Firstly, a [forum](https://forum.mattermost.com/) is hosted by the company to answer question and let the community have a place to talk about their issues with mattermost and discuss its development.
Since Mattermost is a communication tool, they also have deployed a [Mattermost Server](https://community.mattermost.com) for their community.
To help people deploy their own server, administer them, and build around the application, a [detailed documentation](https://docs.mattermost.com/) is available too. Furthermore, they have a [dedicated documentation](https://developers.mattermost.com/) for the contributors of the project.
Mattermost has a [Support ticket website](https://support.mattermost.com/hc/en-us/requests/new) aimed to let people contact via e-mail people who can help them with their problems.
To accompany developers, Mattermost have a [Github organization](https://github.com/mattermost) regrouping all Mattermost-related projects. They also have made available a tag on [StackOverflow](https://stackoverflow.com/questions/tagged/mattermost) and on [Qiita](https://qiita.com/tags/mattermost), a japanese equivalent of the latter.

Sources :

- [Mattermost's support page](https://mattermost.com/support/)
- [Mattermost's contributors community rules](https://developers.mattermost.com/contribute/good-decisions/#)

### Project timeline (with key dates)

| Date | Key Event | Description |
|------|-----------|-------------|
| 2011 | Origin of the project at SpinPunch | Mattermost was originally created as an internal chat tool at SpinPunch, a video game company. [Mattermost.com](https://mattermost.com/open-source) |
| 06-2015 | Open-source release | The Mattermost project was officially released as open-source. [Mattermost.com](https://mattermost.com/open-source) |
| 02-10-2015 | Version 1.0 | Release of Mattermost 1.0 (first stable version). [Wikipedia](https://en.wikipedia.org/wiki/Mattermost) |
| 02-2019 | Series A funding ($20M) | Mattermost raised $20 million to accelerate product development. [Mattermost.com](https://mattermost.com/blog/mattermost-raises-20m-to-help-make-the-world-safer-and-more-productive) |
| 19-06-2019 | Series B funding ($50M) | YC Continuity led a $50 million Series B round, significantly strengthening the company. [Mattermost.com](https://mattermost.com/blog/yc-leads-50m-series-b-in-mattermost-as-open-source-slack-alternative) |

### Evolution of the source code (using sites like [openhub](https://www.openhub.net))

In a Nutshell, Mattermost has had 17,024 commits made by 923 contributors
representing 781,693 lines of code
It took an estimated 218 years of effort (COCOMO model) starting with its first commit in December, 2015
In the lasts 12 month (November 15 2024 — November 15 2025) there was 615 Commits (65 or 11% more than previous 12 months) for 77 Contributors
(minus 4 or 4% from previous 12 months).
The month that have seen the most commits is November 2022 with 390 commits with coming right after, February of 2018 with 321 commits.
The month with the most added lines of codes is and by a lot march 2021 with 68, 842 lines the following month is at "only" 29,574 lines and is July of 2022.
October 2022 was the month with the most contributors, it been 62, after that are two month with both 58 contributors which are October 2019 and October 2021.

Sources : [openhub](https://openhub.net/p/Mattermost)

### Main technical changes over time

Mattermost had a lot of changes on its technical side, since its first public release in 2015.

| Date          | Release                                                                           | Main changes  |
|---------------|-----------------------------------------------------------------------------------|---------------|
| 2015-10-02    | [Server v1.0.0](https://github.com/mattermost/mattermost/tree/v1.0.0)             | First public version of the application. Added Command line tools for IT Admins. Mattermost instances accessible on both mobile and PC via web browser. Its database is hosted either on Postgres or on MySQL. |
| 2015-11-16    | [Server v1.2.1](https://github.com/mattermost/mattermost/tree/v1.2.1)             | Internet Explorer 11 and Safari 9 are the minimum version required to access the web application through Internet Explorer and Safari. |
|  2015-12-16   | [iOS App v1.0](https://github.com/mattermost/mattermost-ios-classic/tree/v1.0)    | iOS Mattermost Application available. Last version of this application will be deployed in 2018, now replaced with the Mobile application. |
| 2016-03-16    | [Android App](https://github.com/mattermost/mattermost-android-classic)           | Android Mattermost Application made available with Mattermost v2.1.0. The application required Android 4.4.2+ but was discontinued with its last released in 2018, now replaced with the Mobile application.  |
| 2016-05-27    | [Server v3.0.3](https://github.com/mattermost/mattermost/tree/v3.0.3)            | Android and iOS applications must be on their 3.0.0 minimum release to access Mattermost Servers. The version 1 API is no longer supported and the Web Service API is upgraded to version 3. The database has also been drastically changed from version 2.0. |
| 2016-07-18    | [Desktop v1.3.0](https://github.com/mattermost/desktop/tree/v1.3.0)               | First public version of the official Desktop Mattermost application.  |
| 2017-04-27    | [Server v3.7.5](https://github.com/mattermost/mattermost/tree/v3.7.5)             | Backwards compatibility with the old CLI tool removed.    |
| 2017-07-10    | [Mobile v1.0](https://github.com/mattermost/mattermost-mobile/tree/v1.0.39)       | First public version of the official Mobile Mattermost application.   |
| 2017-17-18    | [Server v3.9.2](https://github.com/mattermost/mattermost/tree/v3.9.2)             | Firefox ESR 45 no longer supported for the web application.   |
| 2019-10-16    | [Server v5.16.0](https://github.com/mattermost/mattermost/tree/v5.16.0)           | Internet Explorer 11 no longer supported. |
| 2020-12-16    | [Server v5.30.0](https://github.com/mattermost/mattermost/tree/v5.30.0)           | PostgreSQL 9.4 and below is no longer supported and Mattermost now requires PostgreSQL version 10 or above.    |
| 2021-01-18    | [Server v5.29.2](https://github.com/mattermost/mattermost/tree/v5.29.2)           | Mattermost Server now requires Go version 1.14.6 to run.  |
| 2021-10-13    | [Server v6.0.0](https://github.com/mattermost/mattermost/tree/v6.0.0)             | Minimum support for MySQL databases is now version 5.7.12 and above. Support for the Mattermost Desktop App on Windows 7 no longer provided.  Mattermost build on Go language version 1.16.7. |
| 2022-11-16    | [Server v7.5.0](https://github.com/mattermost/mattermost/tree/v7.5.0)             | Minimum required version for Google Chrome and Microsoft Edge is now v106+.   |
| 2023-01-16    | [Server v7.7.0](https://github.com/mattermost/mattermost/tree/v7.7.0)             | Minimum MacOS version is now 11+. |
| 2023-03-16    | [Server v7.9.0](https://github.com/mattermost/mattermost/tree/v7.9.0)             | Firefox minimum version is 102+, Safari minimum version is 16.2+, Windows 10 now is the minimum version for Windows, Chromium and Edge minimum version is 110+.   |
| 2023-10-16    | [Server v9.1.0](https://github.com/mattermost/mattermost/tree/v9.1.0)             | Chromium minimum supported version is now 116+.   |
| 2023-11-02    | [Server v9.2.0](https://github.com/mattermost/mattermost/tree/v9.2.0)             | Edge minimum supported version is now 116+.   |
| 2023-12-15    | [Server v9.3.0](https://github.com/mattermost/mattermost/tree/v9.3.0)             | Firefox minimum supported version is now 115+ and Chromium's is 118+.   |
| 2024-01-16    | [Server v9.4.0](https://github.com/mattermost/mattermost/tree/v9.4.0)             | Edge minimum supported version is now 118+.   |
| 2024-05-16    | [Server v9.8.0](https://github.com/mattermost/mattermost/tree/v9.8.0)             | Edge and Chromium minimum supported versions are now 122+.   |
| 2024-06-14    | [Server v9.9.0](https://github.com/mattermost/mattermost/tree/v9.9.0)             | macOS minimum supported versions is now 12+ and Safari's is now 17+.   |
| 2024-08-16    | [Server v9.11.0](https://github.com/mattermost/mattermost/tree/v9.11.0)           | Ubuntu Noble support added.  |
| 2024-09-16    | [Server v10.0.0](https://github.com/mattermost/mattermost/tree/v10.0.0)           | MySQL servers no longer supported    |
| 2025-03-14    | [Server v10.6.0](https://github.com/mattermost/mattermost/tree/v10.6.0)           | Minimum supported version of PostgreSQL is now v13+. End of support for PostgreSQL v11 and v12.  |
| 2025-10-16    | [Server v11.0.1](https://github.com/mattermost/mattermost/tree/v11.0.1)           | Minimum supported version of PostgreSQL is now v14+. End of support for PostgreSQL v13.  |
| 2025-11-14    | [Server v11.1.0](https://github.com/mattermost/mattermost/tree/v11.1.0)           | Mattermost Web application now using React 18 instead of React 17.    |

Sources :

- [Mattermost's Server legacy changelog](https://docs.mattermost.com/product-overview/unsupported-legacy-releases.html)
- [Mattermost's Server v10 changelog](https://docs.mattermost.com/product-overview/mattermost-v10-changelog.html)
- [Mattermost's Server v11 changelog](https://docs.mattermost.com/product-overview/mattermost-v11-changelog.html)
- [Mattermost's Server v11 changelog](https://docs.mattermost.com/product-overview/mattermost-v11-changelog.html)
- [Mattermost's Desktop application changelog](https://docs.mattermost.com/product-overview/desktop-app-changelog.html)
- [Mattermost's Mobile application changelog](https://docs.mattermost.com/product-overview/mobile-app-changelog.html)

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

Integrations and dialogs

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

Sources: [Mattermost site web](https://docs.mattermost.com/product-overview/mattermost-v11-changelog.html)

## Development process

*The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site.*

### Who decides what's in a release?

15 days before a release a meeting is organized with the leads and the project managers to decide which major features will be out for the release, most of the time the decision is taken because of bugs so the release is just postponed to a future update. Then the the release manager will post the checklist and verify that all items on the checklist are complete. After that the leads finalize the roadmap for the next release so that the marketing team can start drafting blog post, tweet, and email for the release announcement.

Source: [Mattermost documentation](https://mattermost-docssandrospadaro.readthedocs.io/en/latest/process/feature-release.html)

- Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

### Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

A [contributor license agreement](https://spinpunch.wufoo.com/forms/r3z8zqm0ew6pcc) is required to be signed before contributing to Mattermost's codebase, like many open-source projects, in order to protect both the company behind the project and the contributor. The Intellectual Property of Mattermost is managed by the eponymous organization "Mattermost, Inc.".

Sources :

- [Mattermost's developer documentation](https://developers.mattermost.com/contribute/expectations/)
- [Mattermost's contributor agreement](https://mattermost.com/mattermost-contributor-agreement/)

### Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc)

Mattermost does provide intermediate development releases for testing purposes, but in a structured and controlled way.

- Release Candidates (RC)

Before major or security releases are finalized, Mattermost publishes release candidates (RC). These RC builds allow administrators to:

- test upcoming changes
- validate compatibility in their environments
- report problems before the final version is released

This makes RCs the main publicly available “testing” builds.

- Extended Support Releases (ESR)

Mattermost also offers Extended Support Releases, which are long-term stable versions with:

- fewer updates
- security and major bug fixes applied to earlier releases over a longer period

These ESR versions are not development builds, but they allow organizations to plan upgrades and test new ESRs before the older one reaches end of life. This makes RCs the main publicly available “testing” builds.

- No public nightly builds for the server

Mattermost does not provide nightly or continuous development snapshots of the server to the public, unlike some open-source projects that publish experimental builds every night.
Monthly feature releases and RCs are the main way users can test upcoming changes.

- Desktop application

For the Desktop app, development builds are made available (e.g., nightly or pre-release versions), so power users can test new features earlier.

### How long is the development cycle between releases? Can the project dev process be considered as agile? Why?

Mattermost follows a monthly release cycle for its main server versions. A new version is usually published on the 16th of each month, as explained in their official release documentation and blog posts. Their feature release process also follows this monthly rhythm, which shows that updates are delivered frequently and regularly.
Because of these frequent releases, the Mattermost development process can be considered agile. The project uses iterative planning, where priorities are reviewed and adjusted continuously. Their release planning is done quarterly, but the roadmap is flexible and can change based on community input or new priorities. This ability to adapt, combined with regular time-based releases, shows that Mattermost applies agile principles such as short development cycles, continuous feedback, and incremental delivery.

Sources :

- [Mattermost's handbook Feature release process](https://handbook.mattermost.com/operations/research-and-development/product/release-process/feature-release.md)
- [Mattermost Documentation Server Releases](https://docs.mattermost.com/product-overview/mattermost-server-releases.html)

Sources : [Mattermost's official website](https://docs.mattermost.com/product-overview/release-policy.html)

## Contributing to the software

*There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here.*

*This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation.*

## Conclusion

*Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?*

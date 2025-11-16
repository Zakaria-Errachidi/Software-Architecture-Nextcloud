# Mattermost

*LEPETZ Thimothée, LEVRAULT Léa, ADJADA Obine, JOAO Ethan*

## Context

### What is the purpose of the software?
* What is the purpose of the software?

Mattermost is an open-source collaboration platform designed for teams that need secure, reliable, and mission-critical communication. It brings together messaging, file sharing, and workflow tools in one place, helping teams stay organized and focused. What makes Mattermost stand out is its flexibility and full control unlike traditional platforms such as Slack or Teams, it can be fully customized and self-hosted. This means organizations can integrate their own tools, build custom apps, and keep their data entirely on-premises for maximum privacy. Security is at the heart of Mattermost.
It’s trusted by highly sensitive organizations, including the U.S. Navy and companies in regulated industries, because of its strong encryption, compliance features, and private cloud options. Beyond chat, it also supports audio calls, runbooks, and DevSecOps integrations to streamline CI/CD workflows, cybersecurity operations, and IT incident responses. In short, Mattermost is more than just a chat app, it’s a secure and adaptable communication hub built for serious work. It helps teams coordinate efficiently, protect their information, and stay resilient even in demanding or sensitive environments.

Sources: [https://mattermost.com/platform-overview/](https://mattermost.com/platform-overview/)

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

* What are the main technologies used?
* Approximate number of users (if possible)
* Success story: one particularly successful use of the software


## Stakeholders

### Who initiated the project?

Mattermost was initiated in 2011 by SpinPunch, an online gaming studio founded by Ian Tien. At that time, the team was using an HTML5 game engine and had developed an internal messaging tool to communicate during game development. Facing limitations with existing solutions, they decided to repurpose and improve their own internal messaging tool. In 2015, Ian Tien and his team transformed this tool into a full open-source project, giving birth Mattermost, a team communication platform designed as an open-source alternative to Slack.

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

Sources: https://mattermost.com/open-source/

* Who are the main current contributors?
* Who are the main users?
* How is organized the community? (forums, mailing list, web site, etc)


## Evolution of the project


* Project timeline (with key dates)
* Evolution of the source code (using sites like [openhub](https://www.openhub.net))
* Main technical changes over time

### Main functional changes over time

Mattermost introduced several functional changes between versions 11.0 and 11.1, including UI improvements, administration features, integration enhancements, removals and bug fixes.

User interface

* Added pop-out thread windows in the Desktop App
* Desktop app version now shown and copyable
* Updated pre-packaged plugins (GitHub, GitLab, Jira, Boards, Calls, MS Teams)
* Removed MS Teams Sync plugin
* French language support downgraded (Beta → Alpha)

Administration

* Admins can now edit user attributes in the System Console
* Added advanced attribute-based access control options
* Updated SAML signature to SHA256; added FIPS-compliant images

Intégrations and dialogs

* Added Date and DateTime dialog types
* Improved interactive dialogs (dynamic refresh, multi-select, forms)
* New plugin hook: EmailNotificationWillBeSent

Functional deprecations and removals

* Playbooks v1, Bleve Search, and MySQL support removed
* GitLab SSO removed from Team Edition
* Deprecated mmctl commands removed
* Archived channels always visible; related setting removed

Bug fixes

* Fixed messaging permissions between users without shared teams
* Fixed unnecessary email verification for SAML/LDAP users
* Fixed thread view crashes and Elasticsearch issues for new users
Sources: https://docs.mattermost.com/product-overview/mattermost-v11-changelog.html

- Project timeline (with key dates)
- Evolution of the source code (using sites like [openhub](https://www.openhub.net))

In a Nutshell, Mattermost has had 17,024 commits made by 923 contributors
representing 781,693 lines of code
It took an estimated 218 years of effort (COCOMO model) starting with its first commit in December, 2015
In the lasts 12 month (November 15 2024 — November 15 2025) there was 615 Commits (65 or 11% more than previous 12 months) for 77 Contributors
(minus 4 or 4% from previous 12 months).
The month that have seen the most commits is November 2022 with 390 commits with coming right after, February of 2018 with 321 commits.
The month with the most added lines of codes is and by a lot march 2021 with 68, 842 lines the following month is at "only" 29,574 lines and is July of 2022.
October 2022 was the month with the most contributors, it been 62, after that are two month with both 58 contributors which are October 2019 and October 2021.

https://openhub.net/p/Mattermost

- Main technical changes over time
- Main functional changes over time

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


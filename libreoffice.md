# LibreOffice

*Noah HENOCH - Tom OUVRY - Enzo COURCEL - Anthony DUBART*

[LibreOffice source](https://github.com/LibreOffice/core/tree/master)

## Context

### What is the purpose of the software?

The primary purpose of the free and open-source software LibreOffice is to serve as a powerful office suite that enhances user creativity and productivity.
It is designed to be a complete set of office tools, including applications for word processing (Writer), spreadsheets (Calc), presentations (Impress), drawings and diagrams (Draw), database management (Base), and mathematical formulas (Math).
It is built to be a reliable and versatile alternative to other office suites, supporting the modern, open OpenDocument Format (ODF) natively while also maintaining compatibility with other major formats, such as those used by Microsoft Office.

Sources:

- [What is LibreOffice?](https://www.libreoffice.org/discover/libreoffice/)
- [Who are we?](https://www.libreoffice.org/about-us/who-are-we/)

### What are the main technologies used?

LibreOffice is a large open-source office suite primarily written in C++, with additional components in Java, Python and XML. It is based on the UNO (Universal Network Objects) component model, which defines interfaces and communication between its different modules (Writer, Calc, Impress, etc...).

The graphical user interface relies on the VCL (Visual Class Library), which abstracts platform-specific drawing using backends like GTK, Qt, and Windows API.

For document formats, LibreOffice uses ODF (OpenDocument Format), an XML-based standard. Scripting and automation can be done in Python, LibreOffice Basic, or JavaScript through the UNO API.

Sources :

- [Automate your office tasks with Python macros](https://christopher5106.github.io/office/2015/12/06/openoffice-libreoffice-automate-your-office-tasks-with-python-macros.html)
- [LibreOffice API](https://api.libreoffice.org/)

### Approximate number of users (if possible)

The Document Foundation estimates that there are 200 million active LibreOffice users worldwide; approximately 25% are students and 10% are Linux users, who usually find LibreOffice as part of their preferred distribution.

Source:

- [LibreOffice History](https://opensource.com/article/18/9/libreoffice-history)

### Success story: one particularly successful use of the software

LibreOffice in the Hungarian Court System (2015)

The Hungarian Court System has a long tradition of using open-source software to reduce costs. It began in 2000 when the Metropolitan Court adopted Sun Ray thin clients with StarOffice 5.2 for judges and clerks. The success of this project led to continued use of open-source solutions, and by 2005, Linux desktops were introduced.

Between 2003 and 2010, the courts saved approximately €870,000 in software license costs.

In 2013, the National Office for the Judiciary (NOJ) was established to manage IT centrally across all Hungarian courts. Under the leadership of Norbert Laky, who had previously overseen the successful OpenOffice/LibreOffice migration at the Metropolitan Court, LibreOffice became mandatory across all 158 court buildings.

The migration process was smooth — e-learning materials were developed using Moodle, and in-house support capabilities (L1/L2) were built. The courts also adopted Alfresco as their document management system because of its strong integration with LibreOffice.

Today, LibreOffice runs on about 8,000 desktops nationwide, with fewer than 5% still using Microsoft Office for specific applications (like accounting).

Source:

- [LibreOffice Success Stories](https://mautic.collaboraoffice.com/asset/10:use-cases-libreoffice-successespdf)

## Stakeholders

### Who initiated the project?

The LibreOffice project was initiated in September 2010 by a group of key developers and community members from the existing OpenOffice.org project.
These individuals, concerned about the future direction of the suite following Oracle's acquisition of Sun Microsystems, created a fork of the codebase and established an independent entity known as The Document Foundation (TDF).
The creation of TDF and the launch of LibreOffice were driven by the goal of providing a vendor independent, open, and community focused platform for the development of the office suite.

Source:

- [LibreOffice - Wikipedia](https://en.wikipedia.org/wiki/LibreOffice)

### Who are the main current contributors?

From the release info for LibreOffice 25.2:

The release had contributions from 176 developers.

47% of the code-commits came from ~50 developers employed by ecosystem companies (such as Collabora and allotropia) and other organizations.

31% from 7 developers employed by The Document Foundation.

22% from 119 individual volunteer developers.

Source:

- [The Document Foundation Blog](https://blog.documentfoundation.org/blog/2025/02/06/libreoffice-25-2)

### Who are the main users?

The main users of LibreOffice are individuals, educational institutions, public administrations, and businesses who prefer a free and open-source office suite.
A large portion of users are students and Linux users, since LibreOffice is often included by default in many Linux distributions.

- [LibreOffice History](https://opensource.com/article/18/9/libreoffice-history)

### How is organized the community? (forums, mailing list, web site, etc)

The LibreOffice community is organized around The Document Foundation (TDF), a non-profit organization that coordinates global development, communication, and governance. The project emphasizes openness and decentralization, with contributors from all around the world collaborating through various online platforms.

Communication primarily happens through mailing lists, which remain the main discussion channel for both global and local (native-language) communities. There are mailing lists dedicated to development [libreoffice@lists.freedesktop.org](mailto:libreoffice@lists.freedesktop.org), quality assurance, documentation, design, marketing, localization, and user support.

For real-time discussions, community members use IRC channels on Libera.Chat.
Questions and support are also available through the Ask LibreOffice platform a web-based Q&A site similar to Stack Overflow and via community forums like Nabble.

The community’s coordination and information sharing take place through the official website and the wiki, which provide documentation, project roadmaps, and contribution guidelines.
Local “Native Language Communities” maintain their own websites, mailing lists, and support forums to help users in their languages.
In addition, The Document Foundation manages an authentication and infrastructure system (Single Sign-On, Gerrit code review, Bugzilla, etc.) that enables developers, translators, and QA contributors to collaborate efficiently.

Sources:

- [LibreOffice Community - Official Site](https://www.libreoffice.org/community/get-involved/)
- [LibreOffice - Mailing Lists](https://www.libreoffice.org/get-help/mailing-lists)
- [The Document Foundation Wiki](https://wiki.documentfoundation.org/Main_Page)
- [Ask LibreOffice](https://ask.libreoffice.org/)
- [IRC on Libera.Chat](https://wiki.documentfoundation.org/Website/IRC)

## Evolution of the project

### Project timeline (with key dates)

Date and Key Event

1985: Release of Star-Writer I by Marco Börries.

1992: First version of StarOffice 1.0.

1999: Sun Microsystems acquires StarDivision.

13 October 2000: Sun open-sources StarOffice to create OpenOffice.org.

30 April 2002: Release of OpenOffice.org 1.0.

October 2005: Release of OpenOffice.org 2.0.

October 2008: Release of OpenOffice.org 3.0.

26 January 2010: Oracle acquires Sun Microsystems.

28 September 2010: Announcement of The Document Foundation (TDF) and creation of the LibreOffice fork.

January 2011: First stable release of LibreOffice — LibreOffice 3.3.

17 February 2012: Legal establishment of The Document Foundation in Berlin (as a Stiftung).

February 2013: Release of LibreOffice 4.0 with many improvements (import filters, etc.).

August 2015: Release of LibreOffice 5.0.

28 September 2015: LibreOffice celebrates its 5th anniversary.

2021: Releases of LibreOffice 7.1 (3 February) and 7.2 (19 August).

28 September 2025: LibreOffice celebrates its 15th anniversary since the announcement of the fork.

Sources:

- [LibreOffice Timeline  LibreOffice - Free and private office suite - Based on OpenOffice - Compatible with Microsoft](https://www.libreoffice.org/about-us/libreoffice-timeline)
- [History - The Document Foundation Wiki](https://wiki.documentfoundation.org/History)
- [Appendix B Open Source, Standards, Document](https://documentation.libreoffice.org/assets/Uploads/Documentation/en/GS5.2/HTML/GS5216-OpenSourceStandardDoc.html)
- [Getting Started Guide 24.8 - Appendix B, Open Source, Open Standards, OpenDocument](https://books.libreoffice.org/en/GS248/GS24815-OpenSourcesStandardsDoc.html)
- [The history & pre-](https://es.libreoffice.org/assets/libocon2020/Slides/2020-10-16-libreoffice-history.pdf)
- [Five years of LibreOffice - The Document Foundation Blog](https://blog.documentfoundation.org/blog/2015/09/28/five-years-of-libreoffice/)
- [Annual Report 2021: LibreOffice releases and updates - The Document Foundation Blog](https://blog.documentfoundation.org/blog/2022/04/08/annual-report-2021-libreoffice-releases-and-updates/)
- [LibreOffice turns 15: a celebration of freedom, collaboration and open technologies and standards - The Document Foundation Blog](https://blog.documentfoundation.org/blog/2025/09/28/libreoffice-turns-15/)

### Evolution of the source code (using sites like [openhub](https://www.openhub.net))

**Note**: OpenHub (formerly Ohloh) has experienced reliability issues since its acquisition by Black Duck Software. Nevertheless, available historical data provides useful indicators of the project's evolution.

#### Overall Project Metrics

According to OpenHub, LibreOffice represents a massive codebase with approximately **7.2 million lines of code** (compared to Apache OpenOffice's 11.2 million). This **35% reduction** demonstrates significant cleanup and modernization efforts since the 2010 fork from OpenOffice.org.

The development effort is estimated at approximately **3,096 years** using the COCOMO model, spanning from the first commit in September 2000 to recent contributions.

**Primary languages breakdown:**

- C++: ~70% (core functionality)
- Java: ~10% (UNO components)
- XML: ~8% (document formats)
- Python, JavaScript: remaining percentage

#### Contributor Activity Evolution

**Growth phase (2010-2015):**

- Started with the fork in September 2010
- Attracted at least **3 new developers per month**
- Reached **1,000 total developers** by October 2015
- Monthly commits: 1,250-3,000 with peaks in early 2014

**Maturity phase (2015-present):**

- Active contributors: decreased from 350 to ~275 annually (consolidation phase)
- Monthly active developers: stable at ~80
- Current code contributors: **298** (OpenHub)
- Total contributors: **~2,000 individuals** (as of October 2024, including OpenOffice.org heritage)

**Comparison with Apache OpenOffice:**

LibreOffice has become the dominant fork with 298 current contributors vs. only 39 for Apache OpenOffice.

#### Recent Activity (2024-2025)

The project maintains strong momentum:

- **LibreOffice 25.2** (February 2025): 176 developers contributed, 647,961 downloads in first week
- Contribution breakdown: 47% from ecosystem companies, 31% from TDF employees, 22% from volunteers
- Regular release cycle maintained with consistent quality improvements

**Sources:**

- [OpenHub LibreOffice Project](https://openhub.net/p/libreoffice)
- [The Document Foundation Blog - Statistics](https://blog.documentfoundation.org/blog/2016/01/01/libreoffice-the-numbers/)
- [LibreOffice 25.2 Release Info](https://blog.documentfoundation.org/blog/2025/02/06/libreoffice-25-2)

### Main technical changes over time

Over the years, LibreOffice has undergone significant technical evolution, beginning with its fork from OpenOffice.org in 2010, which set the stage for a massive cleanup of the inherited StarOffice codebase. Much of the early development effort focused on removing obsolete components, modernizing the architecture, and rewriting large parts of the code in more up-to-date C++, which improved maintainability and opened the door to faster innovation.

As the project matured, the rendering pipeline saw several transformations. The initial attempt to adopt OpenGL was gradually abandoned due to instability on multiple platforms, eventually leading to the adoption of the Skia graphics engine, which brought more reliable rendering and better performance, especially on Windows.

Compatibility with Microsoft Office formats evolved steadily as well, with continuous improvements to the OOXML import/export filters, better support for DOCX, XLSX, and PPTX features, more accurate layout reproduction, and an expanded implementation of Excel functions and VBA interoperability.

The user interface also modernized, most notably with the introduction of the Notebookbar, offering a ribbon-like experience alongside the traditional toolbar model, and new icon themes that harmonized the look across operating systems. The Calc engine benefited from internal optimizations, including a more capable formula interpreter and increased use of parallelism for large spreadsheets.

As part of the project’s expansion, LibreOffice also ventured into the online editing space, leading to the creation of LibreOffice Online, which later evolved mainly through Collabora Online while LibreOffice continued focusing on the desktop suite. Improvements to the build system, the testing framework, and support for modern standards like ODF 1.3 and enhanced PDF export also marked the project’s ongoing modernization.

These technical changes illustrate a long-term effort to streamline the legacy core, adopt more robust rendering and performance technologies, strengthen interoperability, and ensure LibreOffice remains a powerful, open, and modern office suite.

Sources:

- [A brief history of LibreOffice](https://opensource.com/article/23/2/libreoffice-history)
- [LibreOffice Git Lands Its Skia Drawing Code](https://www.phoronix.com/news/LibreOffice-Skia-Landed)
- [LibreOffice 4.1 Release Notes – The Document Foundation](https://wiki.documentfoundation.org/ReleaseNotes/4.1)
- [Development - NotebookBar - Wiki LibreOffice](https://wiki.documentfoundation.org/Development/NotebookBar)
- [ODF – The Document Foundation Wiki](https://wiki.documentfoundation.org/ODF)
- [Security & Quality Backgrounder 2023 - The Document Fundation](https://blog.documentfoundation.org/wp-content/uploads/2023/12/tdf-libreofficesecurity.pdf)

### Main functional changes over time

The main functional changes in LibreOffice over time have centered on significantly improving Microsoft Office interoperability, modernizing the user interface, and expanding its platform reach.

Since its launch, development has focused on enhancing file compatibility with proprietary formats like DOCX and XLSX, often outpacing its predecessor, Apache OpenOffice.

Functionally, this has included constant refinement of features like Track Changes in Writer, the addition of numerous new functions in Calc to match modern spreadsheet standards and the introduction of optional, modern UIs such as the NotebookBar.

Furthermore, the project has expanded beyond the desktop through the development of LibreOffice Online (now supported by ecosystem partners like Collabora), enabling cloud based viewing and editing.

Sources:

- [LibreOffice - Wikipedia](https://en.wikipedia.org/wiki/LibreOffice)
- [LibreOffice timeline — LibreOffice](https://newdesign2.libreoffice.org/changes/156474/en-us/libreoffice-timeline/)

## Development process

*The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site.*

### How long is the development cycle between releases? Can the project dev process be considered as agile? Why?

The LibreOffice development cycle follows a time-based model a new major version is released roughly every six months, typically in February and August. Minor updates (bug fixes and security patches) are then delivered regularly for each branch.

As for whether the process can be considered “agile” the answer is yes, to some extent development is iterative and frequent, with strong community feedback and a low barrier to contributing (for example, through ongoing bugs and patches). However, it is not a full implementation of a formal Agile method (such as Scrum with sprints, daily stand-ups, and a centrally managed product backlog), governance is community-driven and less structured than in a typical Agile team.

Sources:

- [The Document Foundation Wiki - LibreOffice](https://wiki.documentfoundation.org/ReleasePlan)
- [LibreOffice - Wikipedia](https://en.wikipedia.org/wiki/LibreOffice)
- [LibreOffice Development Blog](https://dev.blog.documentfoundation.org/2022/01/20/libreoffice-developer-community)
- [The Document Foundation Wiki - LibreOffice](https://wiki.documentfoundation.org/Development/GetInvolved)
- [Conference LibreOffice](https://conference.libreoffice.org/assets/Conference/Almeria/agilelo.pdf)

### Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc)

Yes, intermediate and development releases of LibreOffice are routinely made available for testing purposes, which is a standard practice for a community driven Free and Open Source Software project.

The project utilizes various stages to ensure stability before a major release.

This includes Nightly Builds, which are produced daily and reflect the most recent code changes.

These are primarily used by core developers and advanced testers.

Closer to an official release, Milestone builds (or Alpha/Beta versions) and Release Candidates (RC) are published.

Release Candidates, in particular, are intended for widespread testing by the general community to catch any last minute, critical bugs before the final stable version is rolled out.

Testers are strongly encouraged to report any issues found in these builds to help improve the final product's quality and stability.

Sources :

- [Development versions | LibreOffice](https://www.libreoffice.org/download/pre-releases/)
- [QA — The Document Foundation Wiki](https://wiki.documentfoundation.org/QA)

## Who decides what's in a release?

LibreOffice follows a time-based release model, which means that releases do not wait for specific features or bug fixes but are based on a predefined schedule. New major versions are released every six months, in February and August.

The **Engineering Steering Committee (ESC)** provides technical guidance on strategic issues and theoretically consists of the best engineers from the community. The ESC's mission is to provide technical advice and resolve technical conflicts.

In case of serious technical problems with a release - for example, if a final Release Candidate has a catastrophic problem - the decision to delay or adjust the release must be made at a meeting of the Engineering Steering Committee.

However, given the community-driven nature of the project, developers choose the features they want to add based on their own needs or those of their clients. The process is therefore more decentralized than in a traditional corporate project.

**Sources:**

- [ReleasePlan - The Document Foundation Wiki](https://wiki.documentfoundation.org/ReleasePlan)
- [Governance | LibreOffice](https://www.libreoffice.org/about-us/governance/)
- [Engineering Steering Committee (ESC) - The Document Foundation Wiki](https://wiki.documentfoundation.org/Development/ESC)

### Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

LibreOffice does not require a Contributor License Agreement (CLA) to contribute code.

Instead of transferring rights or signing a centralized agreement, contributors simply certify that they have the right to submit their work and that it can be used under the project’s existing licenses. This is done implicitly when submitting patches.

According to LibreOffice’s official licensing page:

“There is no requirement to assign your copyright to anyone in order to get your code included into LibreOffice.”

The code contributed to LibreOffice is licensed under a dual license scheme :

Mozilla Public License v2.0 (MPL-2.0)

GNU Lesser General Public License v3+ (LGPL-3.0+)

Contributors keep ownership of their intellectual property; they only grant the necessary rights through this dual license. There is therefore no centralized body that owns all contributed IP, unlike projects that use copyright assignment (e.g., FSF software).

The Document Foundation (TDF) plays a role of license steward, ensuring that all contributions comply with the dual-licensing model, but it does not take ownership of the contributors’ code.

Source :

- [The Document Foundation – License Policy](https://wiki.documentfoundation.org/License_Policy)
- [LibreOffice – Licenses](https://www.libreoffice.org/about-us/licenses)

## Contributing to the software

*There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here.*

*This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation.*

## Conclusion

*Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?*

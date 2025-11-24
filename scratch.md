# Scratch editor

*Leroy Kylian, Nassiri Paul, Michalak Theo, Castre Theo*

[Scratch editor](https://github.com/scratchfoundation/scratch-editor)

## Context

### What is the purpose of the software?

Scratch is a high-level, block-based visual programming language and website aimed primarily at children as an
educational tool, that helps them understand the fundamentals of programming in a simple and enjoyable way.

Scratch promotes creativity and imagination, as users can create their own interactive stories, animations,
and games, as well as collaboration and community, because through its online platform,
users can share their creations, explore other users' projects, and get inspired by them.

Scratch also encourages logical thinking and problem-solving as users naturally learn how to break problems into
smaller steps, plan, and fix errors through debugging while building and testing their project.

### What are the main technologies used?

Scratch is developed using JavaScript, HTML5, and CSS for its interface and functionality.

The main visual programming environnement, where users drag and slot coding blocks together,
is made using Blockly, a javascript open source library created by Google that adds a visual code editor to web
and mobile apps and uses their own Scratch virtual machine represent, run, and maintain the state of computer programs
written with those blocks
Source : [Google Developers](https://developers.google.com/blockly)

### Approximate number of users (if possible)

According to the [Scratch annual report](https://annualreport.scratchfoundation.org/),
as of the end of 2024, Scratch had 140 million registered users and welcomed 21.5 million new users.

### Success story: one particularly successful use of the software

As Scratch is primarily a learning tool for children and beginner programmer, it shines when used to teach,
as [this study](https://www.researchgate.net/publication/378975555) shows.
It has had an impact around the world such as in UK, Kenya, India, Vietnam, Louisiana and Brazil.

## Stakeholders

### Who initiated the project?

Scratch was conceived and designed through collaborative National Science Foundation grants awarded to Mitchel Resnick and Yasmin Kafai in 2003.

Mitchel Resnick (mres on Scratch) and Andrés Monroy-Hernández (andresmh on Scratch) created
Scratch so that people (especially children) all over the world could learn how to code.

Sources :

- [Page from the Scratch Wiki](https://en.scratch-wiki.info/wiki/Who_created_Scratch%3F)
- [Wikipedia page on Scratch](https://en.wikipedia.org/wiki/Scratch_(programming_language))

### Who are the main current contributors?

The **main current contributors** of the Scratch Team (ST) are the staff members who maintain and develop the Scratch website, the editor, and community resources.  
According to the Scratch Wiki, the current active members include (as of 2025):

- **Achal** (*cosmosaura*)  
- **Addae** (*themorningsun*)  
- **Aishat** (*LeopardFlash*)  
- **Amielle** (*originalwow*)  
- **Annie** (*achouse*)  
- **Ben** (*wheelsonfire*)  
- **Chris** (*chrisg*)  
- **Colby** (*codubee*)  
- **Craig** (*noncanonical*)  
- **Cindy** (*floralsunset*)  

These members are part of the **Scratch Team** at the MIT Media Lab, responsible for:

- Developing and maintaining the Scratch website and editor  
- Supporting and moderating the online community  
- Creating educational resources and outreach programs  

A complete and updated list on [Scratch Team page on the Scratch Wiki](https://en.scratch-wiki.info/wiki/Scratch_Team).
Source :

- [Page from Scratch](https://scratch-contributors.github.io/)

### Who are the main users?

Scratch’s primary users are children aged 8 to 16, but the platform also attracts:

- **Teachers and educators**, who use Scratch to teach programming, math, or art concepts.  
- **Parents and mentors**, who introduce their children to basic coding logic.  
- **Students**, who build creative projects, animations, or small games.  

Source :

- [Page from Scratch](https://scratch.mit.edu/help/parents/)

### How is organized the community? (forums, mailing list, web site, etc)

The Scratch community is based on several formats:

- The main one is the [website](https://scratch.mit.edu/), where all available resources can be found.
- There is also a [workshop](https://scratch.mit.edu/explore/projects/all) where you can find all the users’ creations.
- Then, there is a [forum](https://scratch.mit.edu/discuss/) where users can help each other.
- There’s also a [YouTube channel](https://www.youtube.com/@ProfesseurScratch) with many tutorials.

## Evolution of the project

### Project timeline (with key dates)

- **October 2003** The first known version of Scratch, Scratch 11Oct03, is released.
- **October 2005** The first known Scratch project is created.
- **March 2007** The Scratch Forums were released.
- **May 2007** The first stable public version of Scratch, 1.0, was released, along with the Scratch Website.
- **December 2008** The first Scratch Day, an event to celebrate Scratch's release and accomplishments, was hosted.
- **December 2012** The official project with the three millionth ID was shared on the Scratch Website.
- **May 2013**  Scratch 2.0 was released to the public.
- **January 2015** The five millionth account was created.
- **July 2015** The Scratch Website reached 10 million projects.
- **March 2018** The number of shared projects exceeded 30 million.
- **January 2019** Scratch 3.0 was released, and it was officially put on the main Scratch Website.
- **November 2021** The project with the 600 millionth ID was shared.
- **April 2024** The official project with an ID of one billion was made and shared.

Sources : [https://en.scratch-wiki.info/wiki/Scratch_Timeline](Timeline from the Scratch Wiki)

### Evolution of the source code (using sites like [openhub](https://www.openhub.net))

The source code of Scratch has gone through major rewrites, each corresponding to a new generation of the software:

#### Scratch 1.x (2003–2013)

- Developed in **Squeak (Smalltalk)**
- Distributed as a **desktop-only offline editor**
- Limited online interaction (project sharing only)

Sources : [https://en.scratch-wiki.info/wiki/Scratch_1.0](Scratch Wiki)

#### Scratch 2.0 (2013–2019)

- Fully rewritten in **Adobe Flash / ActionScript 3**
- Introduction of the **web-based editor**
- New features such as:
    - **Cloud variables**
    - **New block editor**
- Partially open-source, with Flash preventing full publication

Sources : [https://en.scratch-wiki.info/wiki/Scratch_2.0](Scratch Wiki)

#### Scratch 3.0 (2019–present)

- Completely rewritten using modern web technologies:
    - **JavaScript**
    - **React**
    - **Blockly** (custom fork: *scratch-blocks*)
    - **WebGL** via *scratch-render*
- Organized into a modular open-source architecture:
    - **scratch-vm** (Virtual Machine)
    - **scratch-gui** (Interface)
    - **scratch-blocks** (Block editor)
    - **scratch-render**, **scratch-audio**, **scratch-l10n**, etc.
- Entirely open-source under BSD-3 license
- Active GitHub development using:
    - Continuous Integration
    - Automated testing
    - Frequent fixes and internationalization updates

Sources : [https://github.com/scratchfoundation](Scratch Repositories)

### Main technical changes over time

Over the years, Scratch has undergone several major technical evolutions that have shaped how learners create and share projects:

1. **Transition from Scratch 1.x to Scratch 2.0 (2013)**  
   - Rewriting the editor in Adobe Flash.  
   - Introduction of the online project editor.  
   - More advanced blocks and improved asset management.

2. **Shift to Scratch 3.0 (2019)**  
   - Complete rebuild using HTML5, JavaScript, and WebGL to replace Flash.  
   - Support for tablets and touch interfaces.  
   - Modular “extensions” system allowing interaction with hardware (micro:bit, LEGO, Makey Makey…) and online services.

3. **Growth of cloud features**  
   - Cloud variables enabling real-time interactions between users' projects.  
   - Strengthened moderation and data policies to support a large online community.

4. **Improved performance and accessibility**  
   - Better rendering with WebGL.  
   - Updated sounds, vector graphics support, and enhanced interface accessibility.

5. **Expansion of the Scratch ecosystem**  
   - New APIs for educators and researchers.  
   - Continued development of ScratchJr and offline editors to broaden access across devices.

Across these changes, Scratch has remained faithful to its core mission: making programming accessible, playful, and creative for young learners worldwide.

Sources : [Scratch update history](https://en.scratch-wiki.info/wiki/Scratch_Update_History)

### Main functional changes over time (Scratch)

#### Scratch 1.x (2007–2012)

- First local version based on Flash.
- Introduction of visual blocks, sprites, costumes, and sounds.

#### Scratch 2.0 (2013–2018)

- Modernized online editor.
- Addition of lists, cloning, and early extensions.
- Improved sharing platform.

#### Scratch 3.0 (2019–present)

- Transition to HTML5, tablet-compatible.
- More accessible interface and many new extensions.
- Expanded graphic and audio libraries.

Sources :

- [Wikipedia](https://en.wikipedia.org/wiki/Scratch_)
- [SparkFun Education](https://blog.sparkfuneducation.com/the-changing-faces-of-scratch)
- [Education North Tyneside](https://education.northtyneside.gov.uk/scratch-how-a-colourful-cat-changed-coding-forever)

## Development process

*The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site.*

### How long is the development cycle between releases? Can the project dev process be considered as agile? Why?

Looking at Scratch’s version history:

- Scratch 1.0, 1.1 and 1.2 was released in 2007.
- Scratch 1.3 was released in 2008
- Scratch 1.4 was released in 2009.
- Scratch 2.0 was released in 2013.
- Scratch 3.0 was released 2019.

That suggests major version releases happen roughly every 4–6 years, but there's no fixed schedule.
In fact, some in the community argue that the “pattern” is more coincidental than planned.
Updates are sporadic and seem to only happen for major changes, for example,
Scratch became available as a web-based application following the 2.0 release,
and discarded Flash based technology in the 3.0 release.

Additionally, Scratch is not publicly structured around sprints

Therefore it seems hard to qualify the development process as agile, as the public release cadence is too slow,
and we don’t have evidence of time-boxed sprints or rapid, public-facing iterations.

However, internally, it's quite likely they use incremental and adaptive practices,
because they need to respond to changing web technologies and user/community feedback.
So, they may follow some hybrid model rather than a pure “agile” framework like Scrum

Sources :

- [Scratch version history](https://en.scratch-wiki.info/wiki/Scratch_Versions)
- [Article on The Complete History of Scratch Versions](https://itsmybot.com/complete-history-of-scratch-versions/)
- [Forum discussion on hypothetical 4.0 release](https://scratch.mit.edu/discuss/topic/786316/?page=1#post-8204467)

### Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc)

Yes, but only through GitHub, not through official public release.
Scratch does not provide nightly builds, beta release, or public release candidates.

However :

- All official repositories contain the active development branches.
- Developers can clone and run these version locally.
- Contributors can test features before they are merged by using branches and PR previews.

Thus, intermediate builds exist, but only as source code, not packaged binaries.

### Who decides what's in a release?

Scratch is developed and maintained primarily by the Scratch Team at the MIT Media Lab.
This team is responsible for deciding which features, improvements, and bug fixes go into each release.

The decision-making process is centralized, not community-driven. While external contributions are welcome on GitHub, the roadmap and release priorities are defined internally by the Scratch Team based on:

- Educational goals and child-friendly design principles
- Technical feasibility
- Long-term platform strategy
- Community feedback (issues, forum discussions, educator input)
- Accessibility and safety requirements

Although Scratch is open source, it does not operate with public roadmaps, voting systems, or community-driven governance. External contributors cannot decide what gets included; instead, the Scratch Team reviews pull requests and chooses which ones align with their vision.

Developers explicitly state that “the Scratch Team has final say on what gets merged” in the GitHub contribution guidelines.

Sources :

[Scratch GitHub contribution guidelines](https://github.com/scratchfoundation/scratch-editor/blob/develop/.github/CONTRIBUTING.md)
[Scratch team](https://en.scratch-wiki.info/wiki/Scratch_Team)

### Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

According to the official Scratch GitHub contribution guidelines, **there is no Contributor License Agreement (CLA) required** before contributing to the Scratch codebase.

By submitting a pull request, contributors implicitly agree that their contribution will be included under the project’s existing open-source license (GPLv2 for the Scratch Editor). No separate legal document needs to be signed.

Regarding intellectual property, **yes, it is centrally managed** in practice.  
The Scratch codebase is maintained by the **Scratch Foundation**, which oversees the project, its repositories, and the integration of community contributions. Any contribution merged into the project is governed by the project’s license and maintained under the stewardship of this organization.

Sources :
[Scratch GitHub contribution guidelines](https://github.com/scratchfoundation/scratch-editor/blob/develop/.github/CONTRIBUTING.md)

## Contributing to the software

*There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here.*

*This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation.*

## Conclusion

*Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?*

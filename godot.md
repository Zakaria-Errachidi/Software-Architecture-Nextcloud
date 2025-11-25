# Godot Engine

*Nathan Fastyn, Whitney Wable, Laura Yapo, Thomas Dubleumortier.*

## Context

### What is the purpose of the software?

Godot is a 3D/2D game engine designed to cater to most types of projects, as a general purpose engine.

While you can create console games with it, there is no open source console export due to licensing problems making such use of Godot very hard.
Godot has a fully fledged game editor alongside many tools to help answer most common needs,
such as an animation editor, a code editor, a debugger or a shader editor.

Godot also supports assets from external programs, like 3D scenes from Blender or even has plugins to code in VS code for GDScript and C#.
Godot enables you to code in GDScript which is a Godot specific language, C# or even C++ or other languages if you have GDExtension.

source: [godot_engine](https://docs.godotengine.org/en/stable/getting_started/introduction/introduction_to_godot.html)

### What are the main technologies used?

Godot is an engine made using C++ as its main language, but built with SCons and not the typical Cmake,
because they wanted the most *cross platform and language* friendly possible.

sources: [godot_engine_faq](https://docs.godotengine.org/en/stable/about/faq.html#doc-faq-why-scons),
[godot_engine_index](https://docs.godotengine.org/en/stable/engine_details/development/compiling/index.html)

However, because of the philosophy of the engine, the supported languages are way more diverse, we can use:

- C++
- C#
- GDScript, an independent homemade language, who look like Python but optimized for the Godot Engine.

sources: [godot_engine_language](https://docs.godotengine.org/en/stable/tutorials/scripting/other_languages.html),
[wikipedia](https://en.wikipedia.org/wiki/Godot_(game_engine)),
[godot_engine_gdscript](https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html)

In addition, there are A LOT of other community supported languages made using the official GDExtension, such as:

- Python
- Rust
- JavaScript
- D
- Nim
- Lua, and others...

sources: [godot_engine](https://docs.godotengine.org/en/stable/tutorials/scripting/other_languages.html),
[wikipedia](https://en.wikipedia.org/wiki/Godot_(game_engine))

Again Godot aims to be usable on any kind of device, so they decided to use the most platform independent Rendering Engine:

- OpenGL
- Vulkan
- Direct3D 12

source: [godot_engine](https://docs.godotengine.org/en/stable/about/faq.html)

### Approximate number of users (if possible)

- The exact number of Godot engine users is not officially published. On Android, there are more than 300 applications using the Godot library in 2025. (AppBrain)

source: [appbrain](https://www.appbrain.com/stats/libraries/details/godot/godot)

- A 2025 report estimated that Godot usage had increased by +144% since 2020, demonstrating strong adoption among developers worldwide. (VG Insights)

source: [sensor_tower](https://app.sensortower.com/vgi/assets/reports/The_Big_Game_Engines_Report_of_2025.pdf)

- On Steam, there are between 450,000 and 1.3 million owners of the Godot engine. (SteamDB)

source: [steam](https://steamdb.info/app/404790/charts/)

### Success story: one particularly successful use of the software

- One notable success using the Godot engine is Cassette Beasts, an open-world RPG developed by Bytten Studio and released in 2023.
- The game received strong critical acclaim for its visual design, innovative monster-fusion system, and overall gameplay quality. It was entirely developed using the Godot engine,demonstrating that the open-source tool can deliver professional, commercial-level projects.
- Cassette Beasts became a reference point in the Godot community and helped increase visibility and credibility for the engine among indie developers. (PC Gamer)

source: [cassette-beasts](https://www.pcgamer.com/cassette-beasts-is-the-best-pokemon-game-in-years-and-its-not-even-a-pokemon-game/)

## Stakeholders

### Who initiated the project?

Godot was initially created by 2 persons, Juan Linietsky and Ariel Manzue. It was developed in Argentine, in the city of Buenos Aires, And was first made for companies in Latin America before being publicly released in 2014.
To be more specific, it was Linietsky who decided to release the source code on github, as he was planning on moving away from Argentina.

source: [Wikipédia godot](https://en.wikipedia.org/wiki/Godot_(game_engine))

### Who are the main current contributors?

Founders and Leadership :

- Juan Linietsky (aka reduz) – Co-founder and Lead Developer
- Ariel Manzur (aka punto-) – Co-founder
- Rémi Verschelde (aka akien-mga) – Project Manager for Godot

The Board of Directors of the Godot Foundation also includes: Bastiaan Olij, Clay John, George Marques, HP van Braam, and Julian Murgia.

Main Technical Contributors :
According to the official “Teams” page of Godot Engine, several key contributors are responsible for different areas of development.

- Core: Juan Linietsky, George Marques, HP van Braam
- Build System: Rémi Verschelde, Aaron Franke
- Scripting & GDScript: George Marques, among others
- Rendering: Clay John, Bastiaan Olij, Hugo Locurcio
- Platforms: Pāvels Nadtočajevs, Rémi Verschelde
- Documentation / Website / Community: Hugo Locurcio, Rémi Verschelde, etc

sources: [Contact Godot](https://godotengine.org/contact/) [Teams Godot](https://godotengine.org/teams/) [Governance Godot](https://godotengine.org/governance/)

### Who are the main users?

Based on community poll conducted by Godot this year and a study about Godot Engine, we learnt that the main users of Godot are hobbyist, the rest being a diverse mix of independent game developers, freelancers, small studios, and educators.

Most users are male developers focused on 2D game creation, with a smaller but growing group working on 3D projects and GUI-based applications.
The majority are between 26 and 45 years old, mostly from Europe or North America with a minority in Asia.

Most Godot users are self-taught, who mostly works alone or in a smaller scale in groups of 2–5 people using GDScript as their primary programming language. Their projects are generally non-commercial or passion-driven, with only a minority earning revenue through direct sales or donations on platforms like Itch.io and Steam.

sources: [community poll](https://docs.google.com/forms/d/e/1FAIpQLScKWGJoLEeNW1qrsDfZRfk7gHultapacH5ZhQmo9XRZADW1IQ/viewanalytics)
[study on godot](https://arxiv.org/html/2401.01909v2/#S1)

### How is organized the community? (forums, mailing list, web site, etc)

The Godot community is highly active and well-structured across multiple platforms, fostering collaboration and
knowledge sharing among developers of all levels. The main hub of interaction is the official **Godot Engine website**,
which provides: documentation, tutorials, and access to the source code.

Developers and contributors mainly communicate through the official **Godot forums and the Godot Q&A platform**,
where users can ask questions, share projects, and report bugs.

The community also maintains a strong presence on GitHub, where development is coordinated through issue tracking, pull requests,
and project discussions.

For more dynamic communication, there are **Discord and Matrix** channels where both beginners and advanced users can exchange in real time.

Additionally, the project offers mailing lists for development updates and social media groups on **Reddit, Twitter (X), and Mastodon**
to promote events, showcase projects, and discuss upcoming features.

Overall, the Godot community is considered one of the most open and welcoming in the open-source ecosystem,
with a strong emphasis on transparency, documentation, and inclusivity.

sources: [godot_engine_community](https://godotengine.org/fr/)
         [github_godot](https://github.com/godotengine/godot)
         [reddit_godot](https://www.reddit.com/r/godot/)
         [discord_godot](https://discord.com/invite/godotengine)

## Evolution of the project

### Project timeline (with key dates)

The Godot engine was first code-named “Larvotor” in 2001 during its first phase of development. Over the course of the following ten years, it changed names a few times: first “Legacy”, then “NG3D”, “Larvita”, and finally Godot.
In 2014, Linietsky decided to leave Argentina, releasing the source code for Godot at the same time on a public GitHub.

Godot joined the Software Freedom Conservancy on 4 November 2015. Its first version launched on 15 December 2014, and its second version was released in February 2016. The 3.0 update was launched in 2018, implementing C#.

The 4.0 alpha was released early 2022 and was polished over the year before being fully launched with Vulkan support in 2023.
source: [Wikipédia](https://en.wikipedia.org/wiki/Godot_(game_engine))

### Evolution of the source code (using sites like [openhub](https://www.openhub.net))

According to OpenHub, Godot Engine has logged 78 836 commits (2 036 462 lines of code) by 3 637 contributors.
It seems to be a well established, mature codebase, maintained by a very large development team, and with stable Y-O-Y commits.

On the official GitHub repository, if we look only at the godot part since it got launched in 2014, there are 67 254 commits, 103k stars, and 23.6k forks, based on those commits we can see that the activity bloomed during the Covid era and that now this is stable with around 2k commits every three months.

If we look at the latest big evolution (Godot 4) we can see that they wanted to modernize the entire engine, to improves performance, rendering quality, and the development workflow to support larger, more complex, and more professional games while staying fully open-source and easy to use.

More recently, in version 4.6, most of the work has gone into refinement: faster editors, cleaner visuals, and better profiling or debugging tools.

To graduate his evolution, Godot Engine chose to get a major.minor.patch versioning system :

- Major versions: Breaking changes requiring significant porting (e.g., 3.x → 4.x).

- Minor versions: New features with minimal expected breakage. Some small incompatibilities may occur.

- Patch versions: Bug fixes, security updates, platform support. Fully backwards compatible.

Each major.minor pair forms a stable branch, which then receives patch releases.
A stable branch is supported at least until the next stable branch is released and receives its first patch.
The previous major version becomes a long-term supported branch once a new major is released.
Within a minor series, only the latest patch receives support.

Nowadays Godot is looking at his 4.6 version, but there are still 5 versions who receives fixes for bugs and security issues (3.5 and 4.2), and 3 of them as well get patches that enable platform support (3.6, 4.3 and 4.4).
In addition,of the current stable version 4.5 and the latest minor of v3, version 3.6, still in Beta.

sources: [openhub_godot](https://openhub.net/p/godotengine)
         [github_godot](https://github.com/godotengine/godot)
         [godot_releasse_policy](https://docs.godotengine.org/en/stable/about/release_policy.html)
         [godot_v4_6](https://jettelly.com/blog/godot-4-6-a-first-look-at-what-s-coming-next)
         [godot_v4](https://godotengine.org/article/godot-4-0-sets-sail)

### Main technical changes over time

Over time, the Godot Engine’s technical foundation has undergone substantial transformation, as reflected by its commit history and major architectural revisions.
According to OpenHub and the official GitHub repository, the engine has accumulated tens of thousands of commits from a large and diverse contributor base, indicating a mature, actively maintained, and steadily evolving codebase.

The development pace notably accelerated during the Covid period and has since stabilized, averaging a consistent volume of contributions each quarter.
A major technical milestone came with Godot 4, which represented a full modernization of the engine’s core.

This release introduced a rewritten rendering backend (based on Vulkan), a new multi-threaded architecture for improved performance, and extensive refactoring to support larger-scale, more professional game projects.
These structural changes aimed to significantly boost rendering quality, engine responsiveness, and overall scalability while preserving the engine’s open-source accessibility.

Subsequent versions, such as 4.6, focused on technical refinement: performance optimizations in the editor, cleaner UI rendering, improved debugging and profiling tools, and stabilization of systems introduced in earlier 4.x releases. These updates, while less dramatic than the Godot 4 overhaul, strengthened the engine’s reliability and developer experience.

The engine’s technical evolution is also guided by a clear versioning strategy (major.minor.patch), ensuring predictable cycles of innovation and stability. Multiple branches remain supported simultaneously—including older 3.x and 4.x versions—through bug fixes, security patches, and platform-specific updates, before eventually transitioning to long-term support as new major versions are released.

sources: [openhub_godot](https://openhub.net/p/godotengine)
         [github_godot](https://github.com/godotengine/godot)
         [godot_v4_6](https://jettelly.com/blog/godot-4-6-a-first-look-at-what-s-coming-next)
         [godot_v4](https://godotengine.org/article/godot-4-0-sets-sail)

### Main functional changes over time

Over time, Godot Engine has introduced major functional improvements that expanded what developers can build.
Godot 3 added a modern PBR 3D renderer, C# scripting support, better animation tools, and a clearer scene system, greatly improving both 2D and 3D workflows.

Godot 4 then brought a complete overhaul of key tools, including a redesigned TileMap editor, real-time global illumination (SDFGI), more advanced particles and shaders, a new navigation system with dynamic navmesh baking, and built-in OpenXR support for VR.
These changes made the engine more powerful, modern, and easier to use for complex projects.

sources:    [Godot 3.0](https://godotengine.org/article/godot-3-0-released/)
            [Godot 4.0](https://godotengine.org/article/godot-4-0-sets-sail/)

## Development process

*The aim of that section is to understand how is developed the software, and how the community can contribute to its development. Justify all the answers to those questions with links to "official" documentation found on the project's web site.*

### How long is the development cycle between releases? Can the project dev process be considered as agile? Why?

Godot’s development cycle is relatively fast: the team aims for about three minor releases per year, each following a pattern of roughly three months of feature development and one month of stabilization, with maintenance patches released as needed. Historically, the major version jumps (like from 1.0 to 2.0, or 2.0 to 3.0) took much longer: for example, Godot 1.0 came out in December 2014, 2.0 followed in February 2016, and 3.0 was released in January 2018.

The project’s development process is very agile-like: it uses iterative development, frequent snapshots and betas, and encourages early community feedback, letting features evolve and improve continuously. Because contributors’ availability and community priorities shape which features make it in each cycle, the process remains flexible and responsive. That said, as an open-source, volunteer-driven project, it doesn't use formal sprints or rigid planning like a corporate Scrum team. Nonetheless, the shorter, regular release cycles and the emphasis on feedback and stability reflect core agile values.

sources: [Godot wiki](https://en.wikipedia.org/wiki/Godot_%28game_engine%29), [GodotEngine](https://godotengine.org/article/release-management-4-1/)

### Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc)
Yes — Godot publishes intermediate and development builds explicitly for testing and feedback. 
As stated in the official release policy, pre-release versions (such as alphas, betas, and release candidates) are made available for testing and are not intended for production. 

Moreover, contributors and users are encouraged to test these builds: according to the contribution docs, “Test official pre-release binaries … such as alpha, beta and release candidate (RC) builds.” 
When it comes to development snapshots (sometimes called “dev builds” or “-dev” tags), Godot provides source and binary versions so users can try the very latest features or changes. 
These intermediate versions help catch regressions early, collect community feedback, and stabilize upcoming releases. 

source: [GodotEngine](https://docs.godotengine.org/en/stable/about/release_policy.html?utm_source=chatgpt.com)

### Who decides what's in a release?

Decisions about what goes into a Godot release are made mainly by the maintainers responsible for each area of the engine (called area owners) and the project leadership team.
Area owners review and approve changes within their domain, while project leaders step in when consensus cannot be reached.
The community can propose features through pull requests, but the final decision always rests with the maintainers.

sources: [Godot engine governance](https://godotengine.org/governance/), [Godot Docs Release policy](https://docs.godotengine.org/en/stable/about/release_policy.html)

### Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

Godot does not require a Contributor License Agreement (CLA) to contribute to the engine, and intellectual property (IP) is not transferred to nor managed by any centralized body.

Godot is created and distributed under the MIT License. It doesn't have a sole owner, as every contributor that submits code to the project does it under this same license and keeps ownership of their contribution, the only requirement is to include the license text somewhere in your game or derivative project.

sources: [Godot engine licence](https://docs.godotengine.org/en/stable/about/complying_with_licenses.html)

## Contributing to the software

*There are always some not that hard to fix issues available in open source software. They are usually discarded by lack of interest by the main developer. Find a bug report describing an issue that you are confident to solve. Fix it locally and try to publish it upstream (propose your fix to the dev team. Report your experience here.*

*This year, we focus on the installation step. Please focus your contributions around either improving the documentation or adding scripts to simplify the installation.*

## Conclusion

*Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?*

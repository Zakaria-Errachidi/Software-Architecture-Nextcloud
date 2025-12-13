# MonoGame

*Queste Arthur, Davion Manon, Krzyszkowiak Noé, Bocquet Guénhaël*

## Context

### What is the purpose of the software?

MonoGame is a simple and powerful .NET framework for creating games for desktop PCs, video game consoles, and mobile devices.  
Source: [MonoGame GitHub](https://github.com/MonoGame/MonoGame)

### What are the main technologies used?

MonoGame is built on several key technologies:

- MonoGame is fundamentally a **.NET framework**
- Primarily **C#**, but with **C/C++** components for performance-critical sections and **HLSL** for shader programming
- Support of multiple Rendering backends for compatibility:
**OpenGL**, **DirectX** (10+ and experimental 12), **Vulkan** (experimental)
- MonoGame is based on the architecture of **Microsoft's XNA Framework**, reimplemented for modern platforms  

Source: [MonoGame GitHub](https://github.com/MonoGame/MonoGame)

### Users of MonoGame

Currently the number of users of MonoGame isn't known there is no public data to help understand how much it is used.  
The fact that MonoGame is open-source didn't help to collect data, all the useful data are on the MonoGame website.
We only know that indie game developer use it, some famous indie game using MonoGame are Stardew Valley and Celeste.  
Source: [MonoGame doc website](https://docs.monogame.net/articles/index.html)

### Success story: one particularly successful use of the software

One of the most successful games made with MonoGame is Stardew Valley.  
Developed by a single person, Eric Barone (ConcernedApe), the game was created using MonoGame as its framework.  
It became a worldwide success, selling over 41 million copies as of December 2024 across PC, consoles, and mobile devices.  
Sources: [Stardew Valley website](https://www.stardewvalley.net/press/), [MonoGame website](https://monogame.net/showcase/2d/)

## Stakeholders

### Who initiated the project?

In 2009, José Antonio Farias created a project called XNA Touch to make XNA games run on other devices like iPhone.  
Bill Reiss made SilverSprite, a similar project for the web (Silverlight).  
Later, Dean Ellis and Tom Spilman continued this work, mixed the ideas, and started MonoGame, a better and bigger open-source game framework.  
Sources: [Wikipédia](https://en.wikipedia.org/wiki/MonoGame), [Codemag](https://www.codemag.com/article/1411081/XNA-is-Dead;-Long-Live-the-New-XNA-MonoGame), [Interview](https://www.youtube.com/watch?v=FmOlM6IVZ6s)

### Who are the main current contributors?

The members of the [board team](https://monogame.net/about/) are great contributors on the code or in the infrastructure of MonoGame such as:  

- Dean Ellis as the President
- Marko Jeremic as the Board Chairman
- Dominique Louis as the Treasurer
- Simon Jackson as the Corporate Secretary
- Tom Spilman as the Banking Matters
- Thomas Altenburger as the Board Member  

And they all greatly contribute to the MonoGame [GitHub](https://github.com/MonoGame/MonoGame/graphs/contributors?from=10%2F09%2F2022&to=02%2F11%2F2025), from 2022 to 2025 the others main contributors who aren't on the board member team are [AristurtleDev](https://github.com/AristurtleDev) ,[disappeaTed](https://github.com/disappeaTed) and of course [JakeLegendXIII](https://github.com/JakeLegendXIII).

### Who are the main users?

Here are some of the main users of the MonoGame framework, along with how they use it:

**Stardew Valley**

- Developed by Eric Barone (known as ConcernedApe) using C# and .NET.
- Its modding announcement states that in version 1.5.5, the game switched from XNA to MonoGame (64-bit) to allow broader platform support.
- This indicates MonoGame is used to provide cross-platform compatibility (Windows, Mac, Linux, consoles).
- Use case: A high‐profile indie title using MonoGame to reach multiple platforms.

**Celeste**

- Developed by Maddy Makes Games. The tools page for the game says:

    > FNA & MonoGame... we use them to build the game cross-platform (Mac/Linux/Consoles).
- Use case: An indie platformer leveraging MonoGame for multi-platform deployment.

**Ska Studios**

- Their games were originally built with XNA. And when moving to non-Microsoft consoles they switched to MonoGame (or used it) because XNA no longer supported those targets.
- Use case: A small studio using MonoGame to continue supporting their codebase and deploy across platforms including consoles.

**Sickhead Games**

- The company is known for porting indie games (including console ports) and states involvement with MonoGame.
- Use case: An external studio using MonoGame to help port games and support multiple platforms.

Sources: [GitHub](https://github.com/Dannode36/StardewValleyDecompiled), [Stardew Valley Forums](https://forums.stardewvalley.net/threads/important-announcement-for-modders-stardew-valley-64-bit.8669/), [Celeste Tumblr](https://celestegame.tumblr.com/tools), [Ska Studios Wikipédia](https://en.wikipedia.org/wiki/Ska_Studios)

### How is organized the community? (forums, mailing list, web site, etc)

The community is organized into [GitHub discussions](https://github.com/MonoGame/MonoGame/discussions), [forums](https://community.monogame.net/), a [Discord server](https://discord.com/invite/monogame), a [Reddit sub](https://www.reddit.com/r/monogame/), a [Facebook page](https://www.facebook.com/monogamecommunity).  
Moreover, MonoGame maintains official social media accounts on [X](https://x.com/MonoGameTeam) and [YouTube](https://www.youtube.com/MonoGame).  
Finally, users can contribute directly to the project through the [GitHub issues section](https://github.com/MonoGame/MonoGame/issues).  
Sources: [MonoGame / Community](https://monogame.net/community/)

## Evolution of the project

### Project timeline (with key dates)

- 2009 : José Antonio Farias created XNA Touch, a project to run Microsoft XNA games on iPhone.

- 2009 : Bill Reiss created SilverSprite to run XNA games on the web (Silverlight).

- 2010 : MonoGame started, based on ideas from XNA Touch and SilverSprite.

- 2011/2012 : MonoGame became open source and started to support many platforms (Windows, Mac, Linux, Android, iOS).

- 2013 : First big games made with MonoGame were released (for example [FEZ](https://fr.wikipedia.org/wiki/Fez_(jeu_vid%C3%A9o)) and [Bastion](https://store.steampowered.com/app/107100/Bastion/?l=french)).

- 2015 : MonoGame 3.4  
This version added new tools for developers, making it easier to create and test games.  
It also improved performance, so games could run faster and smoother on different devices.  

- 2020 : MonoGame 3.8  
This version was updated to work with modern .NET Core, the latest Microsoft platform for apps.  
It also fixed many bugs and added better support for new computers and mobile devices, making it easier to create cross-platform games.  

### Evolution of the source code

MonoGame's codebase has grown into a mature, multi-language framework over fifteen years of public development. The OpenHub snapshot from November 2025 reports 27,020 commits by 553 contributors, covering roughly 333k lines of code with C# providing 81% of the codebase, C++ about 14%, and the remainder shared between build scripts and shader assets. Activity is still steady: the project logged 360 commits from 41 distinct contributors between November 2024 and November 2025, even if that volume is 35% lower than the previous year, which signals a stabilization phase after the heavy refactors that accompanied the 3.8 series.

Key structural changes in the repository over the last few cycles illustrate how the framework keeps pace with platform requirements:

| Period | Source evolution highlight | Impact on the codebase |
| --- | --- | --- |
| July 2020 | 3.8 branch switched project templates to modern .NET SDK-style projects and widened .NET Core support, replacing the legacy MonoGame installer tooling. | Simplified project files, removed legacy MSBuild targets, and enabled cross-platform builds through the standard `dotnet` CLI. |
| 2023-2024 | Content pipeline tooling (`MGCB`) moved from global tools into per-project `dotnet-tools.json` manifests, and the recommended target framework stepped up to .NET 9 with 3.8.4.1. | Reduced mismatch between template tooling and runtime packages; repository added new templates and CI scripts to generate tool manifests. |
| October 2024 | v3.8.4.1 release line introduced policy-driven updates (Google 16KB requirement, iOS API updates) plus refreshed project templates and NuGet metadata. | Added platform-specific build fixes (Android/iOS), updated NuGet packaging scripts, and introduced new automation for template regeneration. |
| August-November 2025 | 3.8.5 develop builds integrated experimental DirectX 12 and Vulkan backends, refactored the pipeline builder, and updated SDL/OpenAL native dependencies. | Significant native interop churn (new DX12 bindings, Vulkan memory allocator updates) and content pipeline refactors improving dependency caching and versioning. |

These milestones illustrate that most recent code churn centres on keeping the native backends and tooling current while the managed gameplay API stays comparatively stable. The repository's modular organization (framework, content pipeline, platform templates, native libs) allows these areas to evolve at different speeds without destabilizing the whole framework.

Sources: [MonoGame on OpenHub](https://openhub.net/p/MonoGame), [OpenHub activity](https://openhub.net/p/MonoGame/commits/summary), [Migration for v3.8.x to latest](https://docs.monogame.net/articles/migration/migrate_38.html), [v3.8.4.1 release notes](https://github.com/MonoGame/MonoGame/releases/tag/v3.8.4.1), [v3.8.5-develop.13 prerelease notes](https://github.com/MonoGame/MonoGame/releases/tag/v3.8.5-develop.13)

### Main technical changes over time

| Date | Version / Milestone | Main Technical Changes |
|------|----------------------|-------------------------|
| ~ September 2009 | [XnaTouch / precursor to MonoGame](https://pt.wikipedia.org/wiki/MonoGame) | First iPhone-oriented version: 2D sprites, audio, limited touch input. |
| Late 2011 | [MonoGame 2.0](https://pt.wikipedia.org/wiki/MonoGame) | Official renaming to “MonoGame”, migration to GitHub, extended Mac/Linux support. |
| March 29, 2012 | [MonoGame 2.5](https://pt.wikipedia.org/wiki/MonoGame) | Multi-platform fixes, improved compatibility with XNA 4.0. |
| September 23, 2018 | [MonoGame 3.7](https://community.monogame.net/t/monogame-3-7/10971) | Nintendo Switch support, SDL improvements, DirectX fixes, removal of deprecated APIs. |
| August 10, 2020 | [MonoGame 3.8](https://en.wikipedia.org/wiki/MonoGame) | Move to SDK-style projects, installation via NuGet, modernization of the MGCB content pipeline. |
| August 16, 2024 | [MonoGame 3.8.2](https://monogame.net/blog/2024-08-16-monogame-382) | Migration to .NET 8, MGCB becomes a local tool, UWP support removed. |
| October 2025 | [MonoGame 3.8.4.1 (NuGet)](https://www.nuget.org/packages/monogame.framework.windowsdx) | Full .NET 8 support, updated content pipeline dependencies. |

Migration from older XNA-style project/assembly to modern .NET (SDK-style, NuGet).

Support for newer .NET runtime (.NET 6, .NET 8) and dropping some older technologies (VS 2019, 32-bit build, UWP).

Content pipeline modernization: MGCB tool changes (global → local), updated dependencies (FreeType, FreeImage), improved cross-platform content building.

Expanded platform support: consoles, mobile, Linux/macOS, wider device range.

Addition of more advanced graphics capabilities beyond original XNA scope (RenderTarget3D, multiple windows).

Input/game pad improvements and platform compatibility fixes, performance optimizations.

Removal of legacy APIs or behaviors (e.g., some XNA-only namespaces, scaling/rotation matrix props) requiring developers to adapt.

### Main functional changes over time

Over time, MonoGame has evolved functionally to simplify game development and expand platform support while remaining faithful to its XNA roots.

The framework gradually improved its cross-platform compatibility, now supporting Windows, macOS, Linux, iOS, Android, and major consoles. Development became smoother thanks to the MonoGame Templates and the MGCB Editor, which streamline project setup and content management.

Integration with modern tools such as Visual Studio Code, Rider, and GitHub Actions made MonoGame easier to build and deploy. The content pipeline also gained better caching, compression, and versioning, improving asset handling across platforms.

Finally, automation in builds and community-driven updates accelerated releases, ensuring more stability and faster integration of new features.

Sources: [MonoGame blog](https://monogame.net/blog/), [MonoGame documentation](https://docs.monogame.net/articles/index.html), [GitHub releases](https://github.com/MonoGame/MonoGame/releases)

## Development process

### How long is the development cycle between releases? Can the project dev process be considered as agile? Why?

The development cycle between MonoGame releases is roughly six months for stable versions, with frequent preview builds released in between.

Yes, the process can be considered agile, because the team delivers updates incrementally, publishes regular preview versions for community feedback, and adapts quickly when external changes require fast patches.

Source: [GitHub releases](https://github.com/MonoGame/MonoGame/releases)

### Are intermediate/development release made available for testing purpose? (e.g. nightly builds, milestones, release candidates, etc)

Yes, MonoGame gives development versions so people can test new features before they are fully finished.  

The project makes preview releases that developers can download and try. These versions are not final, but they help the community test new tools, find bugs, and give feedback.  
The [documentation](https://docs.monogame.net/articles/getting_to_know/howto/HowTo_Install_Preview_Release.html) also shows how to install these preview builds with NuGet, so anyone can try them easily.  
A [blog post](https://monogame.net/blog/2024-08-16-monogame-382/) about version 3.8.2 even explains that preview releases are published often (around every two months), before the stable version comes out.
This means the team clearly wants users to test and help improve the next releases.  

So MonoGame provides intermediate releases for testing, and the community is encouraged to use them.  

Source: [The official roadmap](https://docs.monogame.net/roadmap/)  

### Who decides what's in a release?

Release decisions for MonoGame are made collectively by the **Board of Directors** of the MonoGame Foundation, a US-based 501(c)(3) non-profit organization established in September 2023.  

The Board is composed of up to eleven members, including the current leadership: Dean Ellis (President), Marko Jeremic (Board Chairman), Dominique Louis (Treasurer), Simon Jackson (Corporate Secretary), Tom Spilman (Banking Matters), and Thomas Altenburger (Board Member). According to the Foundation's bylaws, the Board manages the business and affairs of the Corporation and makes decisions by majority vote when a quorum of four members is present.  

For release planning, the development community contributes through GitHub discussions, pull requests, and issues, but final decisions on what features, fixes, and changes are included in a release rest with the Board and core maintainers. The [roadmap](https://docs.monogame.net/roadmap/) is published publicly, and monthly board meeting minutes are available on the [Foundation blog](https://monogame.net/blog/meeting) for full transparency.  

Contributors are expected to follow the [contributing guidelines](https://github.com/MonoGame/MonoGame/blob/develop/CONTRIBUTING.md), which emphasize that changes introducing new features should be preceded by a logged issue discussing the change, and that breaking changes must be pre-agreed through community discussion.  

Sources: [MonoGame Foundation About](https://monogame.net/about/), [Foundation Bylaws](https://docs.monogame.net/foundation/), [Contributing Guidelines](https://github.com/MonoGame/MonoGame/blob/develop/CONTRIBUTING.md), [Roadmap](https://docs.monogame.net/roadmap/)

### Is there a contributor license agreement to sign before contributing to the codebase? In the positive case, is the IP managed by a centralized body?

There is no contributor license agreement to sign before any contribution.

However there is a contribution guideline you don't have to sign but have to respect on order to submit any contribution to the codebase.

The [guidelines](https://github.com/MonoGame/MonoGame/blob/develop/CONTRIBUTING.md) try to englobe everything you are not allowed to do.

## Contributing to the software

This year, the focus of our contributions was on the installation step.  
However, none of the issues present in the [MonoGame Git repository](https://github.com/monogame/monogame/issues) or in the [MonoGame documentation repository](https://github.com/MonoGame/docs.monogame.github.io/issues) were related to the installation process.

Therefore, we reviewed the [Getting Stared section](https://docs.monogame.net/articles/getting_started/index.html) of the MonoGame documentation to identify new potential issues but we did not find any.  
So we expended our focus to the documentation as a whole and discovered that, in the [Tutorials section](https://docs.monogame.net/articles/tutorials/index.html), there was a link to a [french article](https://www.demonixis.net/blog/category/tutoriels/tuto-xna/) that no longer exists.

Since no issue mentioned this problem, we created [one](https://github.com/MonoGame/docs.monogame.github.io/issues/210).  
Shortly after, we submitted a [pull request](https://github.com/MonoGame/docs.monogame.github.io/pull/211) to resolve this [issue](https://github.com/MonoGame/docs.monogame.github.io/issues/210).

The validation process for the pull request was straightforward. The fix was simple, no discussion was necessary, and the pull request was merged into the main branch after a week.

## Conclusion

*Your opinion about the software, its design, its evolution, etc.
Was it easy to contribute?*

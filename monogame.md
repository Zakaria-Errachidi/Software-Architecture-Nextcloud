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

1. **Stardew Valley**

- Developed by Eric Barone (known as ConcernedApe) using C# and .NET.
- Its modding announcement states that in version 1.5.5, the game switched from XNA to MonoGame (64-bit) to allow broader platform support.
- This indicates MonoGame is used to provide cross-platform compatibility (Windows, Mac, Linux, consoles).
- Use case: A high‐profile indie title using MonoGame to reach multiple platforms.

1. **Celeste**

- Developed by Maddy Makes Games. The tools page for the game says:

    > FNA & MonoGame... we use them to build the game cross-platform (Mac/Linux/Consoles).
- Use case: An indie platformer leveraging MonoGame for multi-platform deployment.

1. **Ska Studios**

- Their games were originally built with XNA. And when moving to non-Microsoft consoles they switched to MonoGame (or used it) because XNA no longer supported those targets.
- Use case: A small studio using MonoGame to continue supporting their codebase and deploy across platforms including consoles.

1. **Sickhead Games**

- The company is known for porting indie games (including console ports) and states involvement with MonoGame.
- Use case: An external studio using MonoGame to help port games and support multiple platforms.

Sources: [GitHub](https://github.com/Dannode36/StardewValleyDecompiled), [Stardew Valley Forums](https://forums.stardewvalley.net/threads/important-announcement-for-modders-stardew-valley-64-bit.8669/), [Celeste Tumblr](https://celestegame.tumblr.com/tools), [Ska Studios Wikipédia](https://en.wikipedia.org/wiki/Ska_Studios)

### How is organized the community? (forums, mailing list, web site, etc)

The community is organized into [GitHub discussions](https://github.com/MonoGame/MonoGame/discussions), [forums](https://community.monogame.net/), a [Discord server](https://discord.com/invite/monogame), a [Reddit sub](https://www.reddit.com/r/monogame/), a [Facebook page](https://www.facebook.com/monogamecommunity).  
Moreover, MonoGame maintains official social media accounts on [X](https://x.com/MonoGameTeam) and [YouTube](https://www.youtube.com/MonoGame).  
Finally, users can contribute directly to the project through the [GitHub issues section](https://github.com/MonoGame/MonoGame/issues).  
Sources: [MonoGame / Community](https://monogame.net/community/)

## Evolution of the project

- Project timeline (with key dates)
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

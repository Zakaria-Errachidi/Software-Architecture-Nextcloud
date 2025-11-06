# Visual Studio Code  

**Authors**: D. Gomnah – A. Y. Sidiki – M. Babouri – D. Babouri  

[Visual Studio Code Source](https://github.com/microsoft/vscode)


## Context  

### What is the purpose of the software?  

[Visual Studio Code (VS Code)](https://code.visualstudio.com/) is a **free, open-source, cross-platform source-code editor** developed by Microsoft.  
It provides developers with a **fast, lightweight, and extensible environment** for writing, debugging, and managing code in a wide variety of programming languages.  

VS Code combines the speed and simplicity of a code editor with the power of a full integrated development environment (IDE).  
Through its rich **extension ecosystem** and **built-in developer tools**, it supports modern workflows such as web development, DevOps, AI, and cloud engineering.  

**Sources:**  
- [Visual Studio Code Documentation](https://code.visualstudio.com/docs)  
- [VS Code Overview on EduTech Wiki](https://edutechwiki.unige.ch/en/Visual_Studio_Code)  


## Main Technologies Used  

Visual Studio Code is a complex yet elegant example of modern software engineering. Its architecture relies on several powerful open-source technologies that make it both **cross-platform** and **highly extensible**.

### Electron  
[**Electron**](https://www.electronjs.org/docs/latest) is the core framework that allows VS Code to run as a desktop application on **Windows, macOS, and Linux**.  
It combines **Chromium** for rendering the user interface and **Node.js** for backend operations.  
This structure lets developers use web technologies (HTML, CSS, JavaScript) to create a rich, native-like experience without platform-specific code.

### TypeScript  
[**TypeScript**](https://www.typescriptlang.org/) is the main programming language used to build VS Code.  
It adds **static typing**, **interfaces**, and **compile-time error checking** to JavaScript, improving reliability and scalability.  
This makes TypeScript ideal for a large, collaborative project like VS Code.

### Node.js  
[**Node.js**](https://nodejs.org/en) powers backend processes such as file system access, extension management, and communication with the operating system.  
Its asynchronous and event-driven design ensures smooth performance even when handling complex tasks such as Git operations or debugging.

### Monaco Editor  
At the heart of VS Code is the [**Monaco Editor**](https://microsoft.github.io/monaco-editor/), the same engine used in **GitHub Codespaces** and **Azure DevOps**.  
Monaco provides syntax highlighting, IntelliSense, code folding, and search functionalities.  
It is lightweight, customizable, and central to the coding experience in VS Code.

### Extensions Ecosystem and API  
One of VS Code’s biggest strengths is its **extensions system**, accessible via the [**VS Code Marketplace**](https://marketplace.visualstudio.com/vscode).  
More than 100,000 extensions expand its capabilities — from programming languages (Python, Java, C++) to tools like **Docker**, **Kubernetes**, **Prettier**, and **Jupyter**.  

Extensions communicate with the editor through a dedicated **API** based on Node.js and JSON-RPC.  
This modular architecture keeps the core editor lightweight while offering endless customization.

### Additional Technologies  
- [**JSON**](https://www.json.org/json-en.html) – Used extensively for configuration files (settings, keybindings, themes, and launch configurations).  
- [**CSS/HTML**](https://developer.mozilla.org/en-US/docs/Learn/Getting_started_with_the_web/HTML_and_CSS) – Define the user interface and styling inside Electron.  
- [**Git**](https://git-scm.com/) – Deeply integrated for version control, allowing commits, branching, merging, and diff visualization directly within the editor.  

**Further Reading:**  
- [VS Code Architecture (Delft Software Architecture 2017)](https://delftswa.github.io/desosa2017/vscode/chapter.html)  
- [Why VS Code?](https://code.visualstudio.com/docs/editor/whyvscode)  


## Approximate Number of Users  

As of 2025, **Visual Studio Code has over 50 million active monthly users**, making it one of the most popular code editors globally.  
This milestone was announced during Microsoft’s **Build 2025 Developer Conference**, confirming its leadership in modern software development.  

**Sources:**  
- [Visual Studio Code Documentation](https://code.visualstudio.com/docs)  
- [Visual Studio and VS Code Reach 50 Million Developers (InformatiqueNews)](https://www.informatiquenews.fr/visual-studio-et-visual-studio-code-franchissent-le-cap-des-50-millions-de-developpeurs-mensuels-104917)  


## Success Story  

### GitHub Copilot Integration  

One of the most impactful success stories related to Visual Studio Code is the integration of **GitHub Copilot**, the AI-powered programming assistant built with **OpenAI’s Codex** model.  

VS Code was the **first development environment** to natively integrate Copilot, offering AI-driven code completion, contextual explanations, and inline suggestions directly within the editor.  
This innovation transformed how millions of developers write code — increasing productivity, creativity, and learning efficiency.  

Today, VS Code stands at the forefront of **AI-assisted development**, setting new standards for intelligent coding environments.  

**Sources:**  
- [GitHub Copilot in Visual Studio Code](https://code.visualstudio.com/docs/copilot/overview)  
- [Microsoft Developer Blog – AI and Copilot in VS Code](https://developer.microsoft.com/en-us/blog/)  

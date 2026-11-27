# Web and AI Notes

Notes transcribed from the attached handwritten image. Claims and examples below reflect the image; verify dates and technical details before relying on them.

## URLs and paths

- URL means **Uniform Resource Locator**.
- A full URL example: `https://www.mysite.com/files/javascript/myjavascript.js`.
- URLs can also be relative. If a page is at `www.mysite.com/pages/about/mypage.html`, it can refer to an asset with a relative path such as `../../files/javascript/myjavascript.js`.
- An absolute path starts with `/` and goes directly to the site root. For the same page, `/files/javascript/myjavascript.js` refers to that root-level asset.

## HTML page structure

HTML means **HyperText Markup Language**. The image shows `/pages/about/mypage.html` and this simplified structure:

```html
<html>
  <head>
    <!-- Dependencies (mostly) and CSS files can go here. -->
    <script href="/files/javascript/myjavascript.js" />
  </head>
  <body>
    <!-- Content the user can see. -->
    <h1>I am a header level 1</h1>
    <h2>I am a header level 2</h2>
    <p>I am a paragraph</p>
    <img href="URL.jpg" />
  </body>
</html>
```

The image notes that an HTML page is the first file transferred, and that HTML can then embed or link to other URLs. (The snippet is retained as written in the source image; actual HTML normally uses `src` for script and image resources.)

## Protocols and fetching a page

- Protocols are agreed communication patterns that are standardized.
- HTTP (Hypertext Transfer Protocol) is the most common protocol for the web.
- It uses back-and-forth handshakes so the browser and server agree on what content and how that content can be transported.
- The diagram shows a browser making an HTTP request to a server to fetch HTML. The server may then lead to requests for other assets, such as JavaScript, CSS, images (`.jpg`, `.gif`, `.png`), and fonts (`.ico`).

## Agent and project files

- `AGENTS.md`: general instructions for an AI agent starting in a project; different coding agents may use different instruction filenames.
- `.CLAUDE.md`: noted in the image as instructions for Anthropic's coding agent.
- `.CODEX.md`: noted in the image as instructions for OpenAI's coding agent.
- `.agents/`: project configuration directory.
- `.agents/skills/*`: on-demand instructions for the AI; the image says they can be called by `/<skillname>`.
- `~/.agents` or `~/.claude` folders hold global settings; skills can also be registered globally and called as needed.

## AI and building

The image lists these as interesting items or opinions:

- An AI-written song reached number one in the UK “last month.”
- The note-taker found a lot of skills.
- Kris's preferred OS: <https://omarchy.org/>.
- “Coding is no longer the blocker for buildings”; everyone can be a builder, and ideas and AI instructions are the new building tools.

These are preserved as notes from the image, not independently verified claims.

## Computing and accounting timeline

The image gives this timeline:

- 5000 BC to 1200 BC: accountants did arithmetic by hand.
- 1200 BC: abacuses made calculations faster.
- 1910: the slide rule helped accountants and mathematicians calculate faster.
- 1930: mechanical calculators.
- 1960: IBM mainframe computers.
- 1970: digital calculators.
- 1980: spreadsheet programs.
- 2022: “AI is invented.”
- 2027: anyone can build an accounting program.

This timeline is transcribed from the image and may contain approximate or inaccurate dates.

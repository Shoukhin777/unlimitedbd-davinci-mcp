# UnlimitedBD DaVinci MCP

Created and owned by Shoukhin.

Local MCP server for minimized DaVinci Resolve scripting status and explicitly enabled creation of new scratch timelines.

## Setup

Install the pinned official MCP SDK in a separate virtual environment using python -m pip install -r requirements.txt. Launch python server.py --fixture for a synthetic demo. For the actual Resolve application, configure the separately installed vendor scripting environment using the installed developer documentation, start Resolve, enable the appropriate local scripting preference and launch python server.py --resolve from a trusted local MCP client. The server defaults to read-only status. Optional creation requires --allow-create-timeline --scratch-project DemoProject in addition to the mode; only create new Demo-prefixed timelines in a dedicated operator-approved project. Never enable creation in a production editing project.

## Tools

- version
- project_status
- render_status
- capabilities
- create_empty_timeline (explicit opt-in only)

## Tests

Run python -m unittest -v. Real MCP SDK protocol tests use the synthetic adapter, not a running Resolve project.

## Limits

Local stdio only. Requires an independently installed compatible Resolve scripting module and running application for --resolve. Fixture mode is synthetic and labeled. No proprietary SDK or application is bundled. Default read-only; optional creation requires an explicit scratch project and Demo-prefixed unique timeline name. No arbitrary commands, remote shell, project deletion, render start, color grading or Fairlight DSP. No live Resolve editing/rendering certification. Do not expose the server to untrusted clients.

## Discovery

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

#DavinciResolve #BlackmagicDesign #Mcp #ModelContextProtocol #VideoEditing #AiAgents #Python #Automation #OpenSource #UnlimitedbdLabs

MIT license for original code. Blackmagic Design and the MCP SDK retain their separate ownership and licenses.

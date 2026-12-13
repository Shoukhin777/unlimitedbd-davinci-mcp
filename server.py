# Created and owned by Shoukhin.
import argparse
from typing import Any
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from core import Adapter,connect
def make_server(adapter):
    m=MCPServer("unlimitedbd-davinci-mcp",version="0.1.0",instructions="Read-only status by default. Optional timeline creation requires operator opt-in and a dedicated scratch project. Fixture mode is synthetic and not a live Resolve connection.")
    r=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)
    w=ToolAnnotations(readOnlyHint=False,destructiveHint=False,idempotentHint=False,openWorldHint=False)
    @m.tool(annotations=r,structured_output=True)
    def version()->dict[str,Any]:
        """Return the installed application version, or explicitly labeled fixture version."""
        try:return adapter.version()
        except Exception:raise ValueError("version unavailable") from None
    @m.tool(annotations=r,structured_output=True)
    def project_status()->dict[str,Any]:
        """Summarize current project and timeline counts without project names."""
        try:return adapter.project_status()
        except Exception:raise ValueError("project status unavailable") from None
    @m.tool(annotations=r,structured_output=True)
    def render_status()->dict[str,Any]:
        """Summarize the render queue without paths or job IDs."""
        try:return adapter.render_status()
        except Exception:raise ValueError("render status unavailable") from None
    @m.tool(annotations=r,structured_output=True)
    def capabilities()->dict[str,Any]:
        """Describe the configured scope."""
        return {"creation_enabled":adapter.scratch is not None,"fixture":adapter.fixture,"render_start_enabled":False}
    if adapter.scratch is not None:
        @m.tool(annotations=w,structured_output=True)
        def create_empty_timeline(name:str)->dict[str,Any]:
            """Create one new Demo-prefixed timeline in the exact operator-selected scratch project."""
            try:return adapter.create_timeline(name)
            except Exception:raise ValueError("creation refused or uncertain; inspect application before retry") from None
    return m
if __name__=="__main__":
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument("--resolve",action="store_true");g.add_argument("--fixture",action="store_true");p.add_argument("--allow-create-timeline",action="store_true");p.add_argument("--scratch-project");a=p.parse_args()
    if a.allow_create_timeline!=bool(a.scratch_project):p.error("explicit opt-in and scratch project required")
    try:
        if a.fixture:
            from fixture import App
            app=App()
        else:app=connect()
        adapter=Adapter(app,a.scratch_project,a.fixture)
    except Exception:p.error("Resolve unavailable or invalid configuration")
    make_server(adapter).run(transport="stdio")

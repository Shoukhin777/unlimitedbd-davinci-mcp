# Created and owned by Shoukhin.
import unittest,sys
from pathlib import Path
try:from mcp import Client,StdioServerParameters
except ImportError:Client=None
P=Path(__file__).parent
def params(write=False):
    args=["-B",str(P/"server.py"),"--fixture"]
    if write:args+=["--allow-create-timeline","--scratch-project","DemoProject"]
    return StdioServerParameters(command=sys.executable,args=args,cwd=str(P))
@unittest.skipIf(Client is None,"MCP SDK unavailable")
class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_discovery(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.list_tools();self.assertEqual({x.name for x in r.tools},{"version","project_status","render_status","capabilities"});self.assertTrue(all(x.annotations.read_only_hint for x in r.tools))
    async def test_status(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.call_tool("project_status",{});self.assertFalse(r.is_error);self.assertTrue(r.structured_content["fixture"])
    async def test_render(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.call_tool("render_status",{});self.assertFalse(r.is_error);self.assertEqual(r.structured_content["states"],{"complete":1})
    async def test_default_denial(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.call_tool("create_empty_timeline",{"name":"Demo-New"});self.assertTrue(r.is_error)
    async def test_opt_in(self):
        async with Client(params(True),read_timeout_seconds=10) as c:
            r=await c.call_tool("create_empty_timeline",{"name":"Demo-New"});self.assertFalse(r.is_error);self.assertTrue(r.structured_content["fixture"]);q=await c.call_tool("project_status",{});self.assertEqual(q.structured_content["timeline_count"],2);q=await c.call_tool("create_empty_timeline",{"name":"Demo-New"});self.assertTrue(q.is_error)

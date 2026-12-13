# Created and owned by Shoukhin.
import unittest
from core import Adapter
from fixture import App
class Tests(unittest.TestCase):
    def test_version(self):self.assertEqual(Adapter(App(),fixture=True).version()["product"],"DaVinci Resolve Studio")
    def test_fixture_label(self):self.assertTrue(Adapter(App(),fixture=True).version()["fixture"])
    def test_status(self):self.assertEqual(Adapter(App()).project_status()["audio_tracks"],2)
    def test_render(self):self.assertEqual(Adapter(App()).render_status()["states"],{"complete":1})
    def test_default_denial(self):self.assertRaises(ValueError,Adapter(App()).create_timeline,"Demo-New")
    def test_wrong_project(self):self.assertRaises(ValueError,Adapter(App(),"Other").create_timeline,"Demo-New")
    def test_invalid_name(self):self.assertRaises(ValueError,Adapter(App(),"DemoProject").create_timeline,"Other")
    def test_create_duplicate(self):
        a=Adapter(App(),"DemoProject",True);self.assertTrue(a.create_timeline("Demo-New")["created"]);self.assertEqual(a.project_status()["timeline_count"],2);self.assertRaises(ValueError,a.create_timeline,"Demo-New")

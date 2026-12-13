# Created and owned by Shoukhin.
"""Synthetic stand-in used only by automated tests."""
class Timeline:
    def __init__(self,name):self.name=name
    def GetName(self):return self.name
    def GetTrackCount(self,kind):return 1 if kind=="video" else 2
class Project:
    def __init__(self):self.timelines=[Timeline("Initial")]
    def GetName(self):return "DemoProject"
    def GetCurrentTimeline(self):return self.timelines[0]
    def GetTimelineCount(self):return len(self.timelines)
    def GetTimelineByIndex(self,i):return self.timelines[i-1]
    def GetMediaPool(self):return self
    def CreateEmptyTimeline(self,name):
        t=Timeline(name);self.timelines.append(t);return t
    def GetRenderJobList(self):return [{"JobId":"demo-job"}]
    def GetRenderJobStatus(self,i):return {"JobStatus":"Complete","CompletionPercentage":100}
    def IsRenderingInProgress(self):return False
class App:
    def __init__(self):self.project=Project()
    def GetVersion(self):return [21,2,1,7]
    def GetProductName(self):return "DaVinci Resolve Studio"
    def GetProjectManager(self):return self
    def GetCurrentProject(self):return self.project

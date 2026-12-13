# Created and owned by Shoukhin.
"""Minimized Resolve scripting adapter. Vendor SDK supplied separately."""
import re,threading
def count(v,limit=1000):
    if type(v) is not int or not 0<=v<=limit:raise ValueError("invalid count")
    return v
def label(v):
    if not isinstance(v,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 _.-]{0,79}",v):raise ValueError("invalid name")
    return v
def connect():
    import DaVinciResolveScript as sdk
    a=sdk.scriptapp("Resolve")
    if not a:raise RuntimeError("Resolve scripting unavailable")
    return a
class Adapter:
    def __init__(self,app,scratch=None,fixture=False):
        self.app=app;self.scratch=label(scratch) if scratch else None;self.fixture=fixture;self.lock=threading.RLock()
    def version(self):
        with self.lock:
            v=self.app.GetVersion()
            if not isinstance(v,list) or len(v)<3 or len(v)>8 or any(type(x) not in (int,str) or len(str(x))>30 for x in v):raise ValueError("invalid version")
            name=self.app.GetProductName()
            if name not in ("DaVinci Resolve","DaVinci Resolve Studio"):name="unknown"
            return {"version":[str(x) for x in v],"product":name,"fixture":self.fixture}
    def _project(self):
        pm=self.app.GetProjectManager()
        return pm.GetCurrentProject() if pm else None
    def project_status(self):
        with self.lock:
            p=self._project()
            if not p:return {"project_open":False,"fixture":self.fixture}
            t=p.GetCurrentTimeline();r={"project_open":True,"timeline_count":count(p.GetTimelineCount()),"timeline_open":bool(t),"fixture":self.fixture}
            if t:r.update(video_tracks=count(t.GetTrackCount("video"),256),audio_tracks=count(t.GetTrackCount("audio"),256))
            return r
    def render_status(self):
        with self.lock:
            p=self._project()
            if not p:raise RuntimeError("no current project")
            jobs=p.GetRenderJobList()
            if not isinstance(jobs,list) or len(jobs)>1000:raise ValueError("queue unavailable")
            states={}
            for x in jobs:
                i=x.get("JobId")
                if not isinstance(i,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,80}",i):raise ValueError("invalid job id")
                raw=p.GetRenderJobStatus(i).get("JobStatus")
                k={"Complete":"complete","Completed":"complete","Rendering":"rendering","Failed":"failed","Cancelled":"cancelled","Ready":"queued"}.get(raw,"unknown")
                states[k]=states.get(k,0)+1
            return {"job_count":len(jobs),"states":states,"rendering":bool(p.IsRenderingInProgress()),"fixture":self.fixture}
    def create_timeline(self,name):
        name=label(name)
        if not self.scratch or not name.startswith("Demo-"):raise ValueError("creation requires opt-in and Demo- prefix")
        with self.lock:
            p=self._project()
            if not p or p.GetName()!=self.scratch or p.IsRenderingInProgress():raise ValueError("scratch project mismatch or rendering")
            n=count(p.GetTimelineCount())
            if any(p.GetTimelineByIndex(i).GetName()==name for i in range(1,n+1)):raise ValueError("timeline exists")
            t=p.GetMediaPool().CreateEmptyTimeline(name)
            if not t or t.GetName()!=name:raise RuntimeError("creation uncertain; inspect before retry")
            return {"created":True,"name":name,"fixture":self.fixture}

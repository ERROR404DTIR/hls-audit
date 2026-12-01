#!/usr/bin/env python3
"""Static checks for HTTP Live Streaming playlists."""
import argparse,json,sys
from pathlib import Path
def audit(text):
 lines=[x.strip() for x in text.replace("\r","").split("\n") if x.strip()];issues=[];target=None;pending=None;segments=[];master=False;seen=set()
 if not lines or lines[0]!="#EXTM3U":issues.append("missing EXTM3U header")
 for line in lines[1:]:
  if line.startswith("#EXT-X-STREAM-INF:"):master=True;pending="variant"
  elif line.startswith("#EXTINF:"):
   try:pending=float(line.split(":",1)[1].split(",",1)[0])
   except ValueError:issues.append("invalid EXTINF duration");pending=None
  elif line.startswith("#EXT-X-TARGETDURATION:"):
   if "target" in seen:issues.append("duplicate target duration")
   seen.add("target")
   try:target=int(line.split(":",1)[1])
   except ValueError:issues.append("invalid target duration")
  elif line.startswith("#EXT-X-MEDIA-SEQUENCE:"):
   try:seen.add("sequence:"+str(int(line.split(":",1)[1])))
   except ValueError:issues.append("invalid media sequence")
  elif not line.startswith("#"):
   if pending=="variant":pending=None
   elif isinstance(pending,float):segments.append({"uri":line,"duration":pending});pending=None
   else:issues.append("URI without EXTINF: "+line)
 if isinstance(pending,float):issues.append("EXTINF has no following segment URI")
 if not master and target is None:issues.append("media playlist missing target duration")
 if target is not None:
  if target<=0:issues.append("target duration must be positive")
  for s in segments:
   if round(s["duration"])>target:issues.append("segment exceeds target duration: "+s["uri"])
 return {"playlist_type":"master" if master else "media","target_duration":target,"segments":segments,"segment_count":len(segments),"endlist":"#EXT-X-ENDLIST" in lines,"issues":issues}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("playlist");p.add_argument("--json",action="store_true");a=p.parse_args()
 try:r=audit(Path(a.playlist).read_text(encoding="utf-8"))
 except (OSError,UnicodeError) as e:print("hls-audit:",e,file=sys.stderr);return 2
 if a.json:print(json.dumps(r,indent=2))
 else:
  print("Type:",r["playlist_type"]);print("Segments:",r["segment_count"]);print("Target duration:",r["target_duration"])
  for x in r["issues"]:print("ERROR",x)
 return 1 if r["issues"] else 0
if __name__=="__main__":raise SystemExit(main())

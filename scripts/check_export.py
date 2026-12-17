"""Read-only delivery check using decoded frame timestamps.

Prints a JSON report and exits with 0 if size, frame count, cadence (1 ms tolerance)
and optional audio all match; otherwise exits with 1. Requires ffprobe on the PATH.
"""
import argparse,subprocess,json
from fractions import Fraction
p=argparse.ArgumentParser(description='Check an exported video: size, frame count, frame cadence and audio.')
p.add_argument('file',help='video file to check')
p.add_argument('size',help='expected size, e.g. 1920x1080')
p.add_argument('fps',type=Fraction,help='expected frame rate, e.g. 30 or 30000/1001')
p.add_argument('frames',type=int,help='expected number of frames')
p.add_argument('--audio',action='store_true',help='require at least one audio stream')
a=p.parse_args()
def probe(*args):
 return json.loads(subprocess.check_output(['ffprobe','-v','error',*args,'-of','json',a.file]))
streams=probe('-show_streams')['streams']
v=next(x for x in streams if x['codec_type']=='video')
t=[float(x['best_effort_timestamp_time']) for x in probe('-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp_time')['frames']]
size=str(v['width'])+'x'+str(v['height'])
errors=[]
if size!=a.size: errors.append('size')
if len(t)!=a.frames: errors.append('frames')
if Fraction(v['avg_frame_rate'])!=a.fps or any(abs(x-t[0]-i/float(a.fps))>0.001 for i,x in enumerate(t)):errors.append('cadence')
if a.audio and not any(s['codec_type']=='audio' for s in streams):errors.append('audio')
print(json.dumps(dict(size=size,frames=len(t),fps=v['avg_frame_rate'],errors=errors)))
raise SystemExit(int(bool(errors)))

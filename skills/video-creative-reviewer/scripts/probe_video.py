#!/usr/bin/env python3
"""Optional objective checks for an MP4: ffprobe/FFmpeg required on PATH."""
import argparse, json, re, subprocess, sys
from pathlib import Path
from fractions import Fraction

def call(cmd):return subprocess.run(cmd,capture_output=True,text=True,check=True)
def probe(p):return json.loads(call(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]).stdout)
def stream(p,kind):return next((s for s in p.get('streams',[]) if s.get('codec_type')==kind),{})
def vhash(p):return call(['ffmpeg','-v','error','-i',str(p),'-map','0:v:0','-c','copy','-f','hash','-hash','sha256','-']).stdout.strip()
def vtiming(p):
    q=call(['ffprobe','-v','error','-select_streams','v:0','-show_packets','-show_entries','packet=pts_time,dts_time,duration_time','-of','json',str(p)]).stdout
    return [tuple(x.get(k) for k in ('pts_time','dts_time','duration_time')) for x in json.loads(q)['packets']]
def srt_check(path,dur):
    content=path.read_text(encoding='utf-8-sig').strip();blocks=re.split(r'\r?\n\s*\r?\n',content);last=0;err=[]
    def ms(st):
        h,m,s,f=map(int,re.split('[:,]',st));return ((h*60+m)*60+s)*1000+f
    for i,b in enumerate(blocks,1):
        ln=b.splitlines()
        if len(ln)<3 or ln[0]!=str(i) or not re.fullmatch(r'\d\d:\d\d:\d\d,\d{3} --> \d\d:\d\d:\d\d,\d{3}',ln[1]):err.append(f'Invalid SRT cue {i}');continue
        a,z=map(ms,ln[1].split(' --> '))
        if not(last<=a<z<=dur*1000+1):err.append(f'SRT cue {i} overlaps or is outside duration')
        if not ''.join(ln[2:]).strip():err.append(f'Empty SRT cue {i}')
        last=z
    return len(blocks),err

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('video',type=Path)
    ap.add_argument('--duration',type=float);ap.add_argument('--fps',type=int);ap.add_argument('--width',type=int);ap.add_argument('--height',type=int);ap.add_argument('--srt',type=Path);ap.add_argument('--decode',action='store_true');ap.add_argument('--loudness',action='store_true');ap.add_argument('--baseline',type=Path)
    a=ap.parse_args();p=probe(a.video);v=stream(p,'video');au=stream(p,'audio');dur=float(p['format']['duration']);issues=[];r={'video':a.video.name,'duration_seconds':dur,'video_stream':{k:v.get(k) for k in ('codec_name','pix_fmt','width','height','r_frame_rate','avg_frame_rate','nb_frames','duration')},'audio_stream':{k:au.get(k) for k in ('codec_name','sample_rate','channels','duration')},'checks':{}}
    def check(name,ok):r['checks'][name]='pass' if ok else 'fail';issues.extend([] if ok else [name])
    check('video_present',bool(v));check('audio_present',bool(au))
    if a.duration is not None:check('target_duration',abs(dur-a.duration)<=0.03)
    if a.width is not None:check('width',v.get('width')==a.width)
    if a.height is not None:check('height',v.get('height')==a.height)
    if a.fps is not None:
        check('fps',Fraction(v.get('avg_frame_rate','0/1'))==a.fps)
        if a.duration is not None and str(v.get('nb_frames','')).isdigit():check('frame_count',int(v['nb_frames'])==round(a.duration*a.fps))
    if v.get('duration') and au.get('duration'):
        check('audio_video_duration_match',abs(float(v['duration'])-float(au['duration']))<=max(0.04,1/(a.fps or 25)))
    if a.srt:
        count,e=srt_check(a.srt,dur);r['srt_cues']=count;issues.extend(e);check('srt_structure',not e)
    if a.decode:
        q=subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(a.video),'-f','null','-'],capture_output=True,text=True)
        check('decode',q.returncode==0)
        if q.returncode:r['decode_error']=q.stderr[-1000:]
    if a.loudness:
        q=call(['ffmpeg','-hide_banner','-nostats','-i',str(a.video),'-vn','-af','ebur128=peak=true','-f','null','-']).stderr
        summary=q.rsplit('Summary:',1)[-1];m=re.search(r'\bI:\s*(-?\d+(?:\.\d+)?) LUFS',summary);tp=re.search(r'Peak:\s*(-?\d+(?:\.\d+)?) dBFS',summary);lra=re.search(r'LRA:\s*(\d+(?:\.\d+)?) LU',summary)
        r['loudness']={'integrated_lufs':float(m.group(1)) if m else None,'true_peak_dbtp':float(tp.group(1)) if tp else None,'lra_lu':float(lra.group(1)) if lra else None};check('loudness_measured',bool(m and tp))
    if a.baseline:
        r['video_stream_hash']=vhash(a.video);r['baseline_video_stream_hash']=vhash(a.baseline)
        check('locked_video_payload',r['video_stream_hash']==r['baseline_video_stream_hash']);check('locked_video_packet_timing',vtiming(a.video)==vtiming(a.baseline))
    r['status']='fail' if issues else 'pass';r['issues']=issues;r['limits']='Mechanical checks only; no certification of product facts, aesthetics, voice intelligibility, subtitle parity with speech, or reproducibility. Compare SRT/stem hashes separately.'
    print(json.dumps(r,ensure_ascii=False,indent=2));return int(bool(issues))
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError,subprocess.CalledProcessError,ZeroDivisionError) as e:
        print(json.dumps({'status':'fail','issues':[str(e)]}));sys.exit(1)

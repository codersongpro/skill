from pathlib import Path
import re,json,sys,argparse,subprocess,shutil,struct,zipfile
ap=argparse.ArgumentParser();ap.add_argument('directory',type=Path);ap.add_argument('--require-audio',action='store_true');ap.add_argument('--ffmpeg');ap.add_argument('--width',type=int,default=1920);ap.add_argument('--height',type=int,default=1080);ap.add_argument('--fps',type=float,default=30);ap.add_argument('--zip',type=Path);a=ap.parse_args()
root=a.directory;raw=(root/'chapters.js').read_text(encoding='utf-8-sig')
chap=json.loads(raw[raw.index('=')+1:].strip().rstrip(';'))
assert chap and [c['number'] for c in chap]==list(range(1,len(chap)+1)),'chapter numbering'
ff=a.ffmpeg or shutil.which('ffmpeg')
if not ff:
    try:
        import imageio_ffmpeg
        ff=imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:raise SystemExit('FFmpeg required; install FFmpeg or pass --ffmpeg')
for c in chap:
    name=f"{c['number']:02}"
    assert c.get('title'),'missing title'
    p=root/'videos'/f'{name}.mp4';s=root/'stills'/f'{name}.png';assert p.is_file() and s.is_file(),f'missing {name}'
    with s.open('rb') as f:
        header=f.read(24);assert header[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',header[16:24])==(a.width,a.height),f'poster dimensions {name}'
    r=subprocess.run([ff,'-hide_banner','-xerror','-i',str(p),'-map','0:v:0','-map','0:a?','-f','null','-'],capture_output=True,text=True,errors='replace')
    assert r.returncode==0,f'decode failed: {name} {r.stderr[-600:]}'
    v=next((line for line in r.stderr.splitlines() if 'Stream #' in line and 'Video:' in line), '')
    assert re.search(rf'\b{a.width}x{a.height}\b',v),f'video dimensions: {name} {v}'
    fps=re.search(r'([\d.]+) fps',v);assert fps and abs(float(fps.group(1))-a.fps)<.01,f'FPS {name}: {v}'
    if a.require_audio:assert 'Audio:' in r.stderr,f'no audio {name}'
    if c.get('duration'):
        d=re.search(r'Duration: (\d+):(\d+):([\d.]+)',r.stderr);assert d,'duration missing'
        dur=int(d[1])*3600+int(d[2])*60+float(d[3]);assert abs(dur-float(c['duration']))<.15,f'length mismatch {name}'
    print('PASS',name,flush=True)
if a.zip:
    with zipfile.ZipFile(a.zip) as z:assert z.testzip() is None, 'ZIP CRC error'
print(f'PASS {len(chap)} chapters')

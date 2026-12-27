from pathlib import Path
import re,json,sys,argparse,subprocess,shutil,struct,zipfile
ap=argparse.ArgumentParser();ap.add_argument('directory',type=Path);ap.add_argument('--require-audio',action='store_true');ap.add_argument('--ffmpeg');ap.add_argument('--width',type=int,default=1920);ap.add_argument('--height',type=int,default=1080);ap.add_argument('--fps',type=float,default=30);ap.add_argument('--zip',type=Path);ap.add_argument('--expected-count',type=int);ap.add_argument('--bgm-duration',type=float,help='Expected seconds of opening/closing music if present');a=ap.parse_args()
root=a.directory;raw=(root/'chapters.js').read_text(encoding='utf-8-sig')
chap=json.loads(raw[raw.index('=')+1:].strip().rstrip(';'))
assert chap and [c['number'] for c in chap]==list(range(1,len(chap)+1)),'chapter numbering'
if a.expected_count is not None:assert len(chap)==a.expected_count,'chapter count mismatch'
names={f"{c['number']:02}" for c in chap}
assert {p.stem for p in (root/'videos').glob('*.mp4')}==names,'stale or missing chapter video'
assert {p.stem for p in (root/'stills').iterdir() if p.suffix.lower() in {'.png','.jpg','.jpeg'}}==names,'stale or missing chapter poster'
ids=[c.get('id') for c in chap if c.get('id') is not None]
assert len(set(ids))==len(ids),'duplicate chapter ID'
ff=a.ffmpeg or shutil.which('ffmpeg')
if not ff:
    try:
        import imageio_ffmpeg
        ff=imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:raise SystemExit('FFmpeg required; install FFmpeg or pass --ffmpeg')
for c in chap:
    name=f"{c['number']:02}"
    assert c.get('title'),'missing title'
    p=root/'videos'/f'{name}.mp4'
    posters=[root/'stills'/f'{name}{ext}' for ext in ('.png','.jpg','.jpeg') if (root/'stills'/f'{name}{ext}').is_file()]
    assert p.is_file() and len(posters)==1,f'missing or duplicate {name}'
    s=posters[0]
    r=subprocess.run([ff,'-hide_banner','-xerror','-i',str(s),'-frames:v','1','-f','null','-'],capture_output=True,text=True,errors='replace')
    assert r.returncode==0 and re.search(rf'\b{a.width}x{a.height}\b',r.stderr),f'poster decode/dimensions {name}'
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
if a.bgm_duration is not None:
    for stem in ('opening','closing'):
        paths=[p for p in (root/'audio').glob(stem+'.*') if p.suffix.lower() in ('.m4a','.mp3','.wav','.ogg','.aac')]
        assert len(paths)==1,f'missing or duplicate BGM: {stem}'
        r=subprocess.run([ff,'-hide_banner','-xerror','-i',str(paths[0]),'-vn','-f','null','-'],capture_output=True,text=True,errors='replace')
        assert r.returncode==0 and 'Audio:' in r.stderr,f'BGM decode: {stem}'
        m=re.search(r'Duration: (\d+):(\d+):([\d.]+)',r.stderr)
        assert m and abs(int(m[1])*3600+int(m[2])*60+float(m[3])-a.bgm_duration)<.25,f'BGM duration {stem}'
if a.zip:
    with zipfile.ZipFile(a.zip) as z:assert z.testzip() is None, 'ZIP CRC error'
print(f'PASS {len(chap)} chapters')

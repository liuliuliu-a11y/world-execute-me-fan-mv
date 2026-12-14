"""Prepare an independent checkout. No network calls and no music download."""
from pathlib import Path
import argparse, json, shutil, subprocess, sys
ROOT = Path(__file__).resolve().parent

def run(*args, folder='.'):
    subprocess.run([str(a) for a in args], cwd=ROOT/folder, check=True)

def prepare():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--audio', type=Path, help='Local recording to conform to the 12,740-frame timeline')
    ap.add_argument('--preview',action='store_true',help='Render stills in each of the four styles')
    ap.add_argument('--canvas-only',action='store_true',help='Skip OpenGL previews for machines without GL 4.3')
    ap.add_argument('--template',action='store_true',help='Write an editable local caption template if one does not exist')
    a = ap.parse_args()
    if not (ROOT/'node_modules/@napi-rs/canvas').exists(): ap.error('Run npm ci first')
    if a.audio and not a.audio.is_file(): ap.error('Audio path not found')
    for folder in ['out','qa/hash','duet/out','duet/qa/hash','line/layers','line/out','nocturne/out','line/tmp/probes','nocturne/tmp/probes']:
        (ROOT/folder).mkdir(exist_ok=True, parents=True)
    run(sys.executable,'-X','utf8','fonts.py')
    for d in ('fonts','art','music'):
        (ROOT/'duet'/d).mkdir(exist_ok=True)
        for f in (ROOT/d).iterdir():
            if f.is_file() and (f.suffix in {'.ttf','.png'} or f.name=='features.json'):
                shutil.copyfile(f,ROOT/'duet'/d/f.name)
    shutil.copyfile(ROOT/'package-lock.json',ROOT/'duet/package-lock.json')
    if a.template:
        target=ROOT/'duet/words.local.json'
        grid=json.loads((ROOT/'duet/phrasing.json').read_text('utf-8'))
        template=[{'spans':['A'+str(i+1) for i in range(len(q['marks']))],'zh':'示例字幕 '+str(q['n'])} for q in grid]
        if not target.exists(): target.write_text(json.dumps(template,ensure_ascii=False,indent=2),encoding='utf-8')
        else: print('Kept existing words.local.json')
    run('node','subtitles.mjs',folder='duet')
    run('node','ink.cjs',folder='line')
    for folder in ('line','nocturne'): run('node','type.cjs',folder=folder)
    if a.audio:
        local=ROOT/'music/local.m4a'
        if a.audio.resolve()==local: ap.error('Pick the original recording, not the output music/local.m4a')
        run('ffmpeg','-v','error','-y','-i',a.audio.resolve(),'-map','0:a:0','-vn','-af',
            'aresample=48000,apad,atrim=end_sample=10192000,asetpts=PTS-STARTPTS',
            '-ac','2','-c:a','aac','-b:a','320k','-map_metadata','-1','music/local.new.m4a')
        (ROOT/'music/local.new.m4a').replace(local)
    if a.preview:
        run('node','preview.mjs')
        if not a.canvas_only:
            for folder in ('line','nocturne'):
                run(sys.executable,'-X','utf8','render.py','--width','960','--select','44,77,139,180,291,325,419',folder=folder)
                for beat in (44,77,139,180,291,325,419):
                    dest=ROOT/'out/preview'/folder
                    dest.mkdir(exist_ok=True,parents=True)
                    shutil.copyfile(ROOT/folder/'tmp/probes'/f'{beat}.jpg',dest/f'{beat}.jpg')
        print('Stills in out/preview')
    print('Ready. Audio input:', 'local' if (ROOT/'music/local.m4a').exists() else 'none, still previews only')

if __name__=='__main__': prepare()

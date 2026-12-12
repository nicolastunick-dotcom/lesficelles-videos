# Assemble l'animatic gris « Famille de Berlin P1 » : usage  python3 assemble.py DOSSIER_RENDU  (contient s01..s17 avec les PNG)  -> animatic-p1-gris-v3.mp4
import sys,glob,subprocess,os,urllib.request
R=sys.argv[1]; os.makedirs('/tmp/asm_work',exist_ok=True); os.chdir('/tmp/asm_work')
B='https://raw.githubusercontent.com/nicolastunick-dotcom/lesficelles-videos/'
for f,u in (('mix.mp3',B+'70b5bba77a1d1b3712926fb89d4aefc46f31e012/famille/mix-p1-v11-apercu.mp3'),('s.ass',B+'claude/project-thread-w74c1s/famille/outils/s.ass')):
    if not os.path.exists(f): urllib.request.urlretrieve(u,f)
for k in range(1,18):
    fs=sorted(glob.glob(f'{R}/s{k:02d}/*.png'))
    with open(f'l{k}.txt','w') as f:
        for p in fs: f.write(f"file '{p}'\nduration {1/15:.5f}\n")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'l{k}.txt','-vf','scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2,fps=15,format=yuv420p','-c:v','libx264','-crf','23',f'v{k}.mp4'],check=True)
open('list.txt','w').write(''.join(f"file 'v{k}.mp4'\n" for k in range(1,18)))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','gris.mp4'],check=True)
F='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
dt=lambda txt,sz,y,a,b:f"drawtext=fontfile='{F}':text='{txt}':fontsize={sz}:fontcolor=white:borderw=3:x=(w-tw)/2:y={y}:enable='between(t,{a},{b})'"
vf=','.join(["tpad=start_duration=0.3:start_mode=clone","ass=s.ass",
 dt('1933 · LE PÈRE',30,90,0.3,3.0), dt('Famille fictive\\, faits réels.',28,80,17.8,21.3), dt('Dialogues imaginés.',28,120,17.8,21.3),
 dt('voter · travailler · commerce · citoyen',24,690,27.2,31.0),
 "drawbox=x=0:y=0:w=540:h=960:color=black:t=fill:enable='between(t,51.0,51.3)'", dt('1938 · LE FILS',34,'(h-th)/2',51.0,53.5),
 dt('PARTIE 2',22,30,60.4,63.0).replace('x=(w-tw)/2','x=w-tw-20'), "fade=t=out:st=62.0:d=1.0"])
subprocess.run(['ffmpeg','-v','error','-y','-i','gris.mp4','-i','mix.mp3','-vf',vf,'-c:v','libx264','-crf','24','-c:a','aac','-t','63.0','-movflags','+faststart',os.path.expanduser('~/rendu-famille/animatic-p1-gris-v3.mp4')],check=True)
print('OK ~/rendu-famille/animatic-p1-gris-v3.mp4')

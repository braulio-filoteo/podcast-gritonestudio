"""Guarda la transcripción de YouTube de un episodio en transcripciones/<n>.json.

Uso: python agregar_transcripcion.py <numero> <archivo>
<archivo> es la respuesta de vidIQ (vidiq_video_transcript) guardada tal cual: un JSON con
"videoId" y "transcription" ("[m:ss] texto" por renglón). Solo se quitan las marcas de sonido
de YouTube ([música], [aplausos]...); el texto hablado queda tal cual, sin resumir ni corregir.
Comprueba que el videoId coincida con el enlace de YouTube del episodio en episodes.json.
Después: python site_build.py, revisar, commit y push (Vercel publica solo)."""
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
n,src=sys.argv[1],sys.argv[2]
eps={e['n']:e for e in json.load(open(os.path.join(HERE,'episodes.json'),encoding='utf-8'))}
if n not in eps: sys.exit(f'No existe el episodio {n} en episodes.json')
d=json.load(open(src,encoding='utf-8'))
yt=eps[n].get('yt','')
if d.get('videoId') and d['videoId'] not in yt: sys.exit(f'El video {d["videoId"]} no es el del episodio {n} ({yt})')
t=d['transcription']
segs=[]
for ts,txt in re.findall(r'\[(\d+(?::\d+)+)\] (.*?)(?=\n\[\d+(?::\d+)+\] |\Z)',t,re.S):
    txt=re.sub(r'\s*\[[^\]\d][^\]]*\]\s*',' ',txt)
    txt=re.sub(r'\s+',' ',txt).strip()
    if txt: segs.append([ts,txt])
if not segs: sys.exit('La transcripción vino vacía')
out=os.path.join(HERE,'transcripciones',f'{n}.json')
json.dump({'fuente':'youtube','video':d.get('videoId',''),'idioma':d.get('language',''),'segmentos':segs},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(f'{out}: {len(segs)} segmentos, último en {segs[-1][0]} (duración del episodio {eps[n]["u"]})')

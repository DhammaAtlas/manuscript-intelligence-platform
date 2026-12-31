"""Optional local synthetic Sinhala OCR only. No download, manuscript or ledger input."""
from __future__ import annotations
import argparse,csv,io,json,os,shutil,statistics,subprocess,tempfile,time,unicodedata
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter,features
from .core import Held,require,digest,strict_load,read_bounded,secure_path
REPO=Path(__file__).resolve().parents[1]
MANIFEST=REPO/'config'/'ocr-model-receipts.json'
MANIFEST_SHA='476837a9b2f0c862463c29cf786412cbff73c90f3985e2109948351979d9f389'
MODEL_CAP=16*1024*1024
MODELS=('tessdata_best','tessdata_fast')
FONTS={'sans':('NotoSansSinhala-Regular.ttf','31f83eec724a27779d1434afc84beabee239c0ff77dc8d04bee9f49c60b23fdd'),'serif':('NotoSerifSinhala-Regular.ttf','c124f62c75ab6829e49ff46fb56ceda7ee18f99b8f90740fab5e27b605eeb193')}
TSV_SHA='59d079bb75d8b3d7c839a3564580cb559e362c93a9d70f234e421c0c3e767e04'
FIXTURES=('අද උදෑසන අපි පුස්තකාලයට ගියෙමු.','ගුරුවරයා පොතේ පිටු හොඳින් කියවයි.','වැස්ස නිසා ගඟේ ජලය වැඩි විය.','කුඩා දරුවෝ පාසලේදී සිංහල ඉගෙන ගනිති.','පැරණි පොත් රැකීම අප සැමගේ වගකීමකි.','විද්‍යාත්මක පර්යේෂණයක් සඳහා නිවැරදි දත්ත අවශ්‍ය වේ.','ශ්‍රී ලංකාවේ උරුමය පිළිබඳ සටහනක් ලිව්වෙමි.','පරිගණකයෙන් අක්ෂර හඳුනා ගැනීම සැමවිටම නිවැරදි නොවේ.')
def normalized(text):return ' '.join(unicodedata.normalize('NFC',text).split())
def distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        n=[i]+[0]*len(b)
        for j,y in enumerate(b,1):n[j]=min(n[j-1]+1,row[j]+1,row[j-1]+(x!=y))
        row=n
    return row[-1]
def model_manifest():
    raw=read_bounded(MANIFEST,65536);require(digest(raw)==MANIFEST_SHA,'model provenance manifest hash mismatch')
    rows=strict_load(raw);require(isinstance(rows,list) and len(rows)==6,'model provenance receipt count')
    by={}
    for r in rows:
        key=(r['repo'],r['path']);require(key not in by and r['repo'] in MODELS and r['path'] in ('LICENSE','README.md','sin.traineddata') and r['status']==200,'model receipt identity/status mismatch')
        require(r['url']==f"https://raw.githubusercontent.com/tesseract-ocr/{r['repo']}/{r['revision']}/{r['path']}",'model receipt URL mismatch');by[key]=r
    require(set(by)=={(m,f) for m in MODELS for f in ('LICENSE','README.md','sin.traineddata')},'incomplete model receipts');return by
def verified_model_bytes(model_root,model):
    require(model in MODELS,'unsupported model');by=model_manifest();base=Path(model_root)/model;verified={}
    for name in ('LICENSE','README.md','sin.traineddata'):
        r=by[model,name];p=secure_path(base/name);require(p.is_file(),'missing local model provenance file: '+name)
        raw=read_bounded(p,MODEL_CAP);require(len(raw)==r['bytes'] and digest(raw)==r['sha256'],'wrong model provenance hash: '+name)
        if name=='LICENSE':require(b'Apache License' in raw and b'Version 2.0' in raw,'model licence not Apache 2.0')
        if name=='README.md':require(b'Apache-2.0' in raw,'model rights assertion missing')
        verified[name]=raw
    return verified['sin.traineddata']
def parse_tsv(raw,stderr):
    require(raw.startswith('level\tpage_num\t') and "Can't open" not in stderr,'invalid OCR instrumentation')
    words=[];scores=[]
    for r in csv.DictReader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r.get('level')=='5' and r.get('text','').strip():
            words.append(r['text']);confidence=float(r['conf']);require(-1<=confidence<=100,'invalid OCR confidence')
            if confidence>=0:scores.append(confidence)
    return ' '.join(words),scores
def run_benchmark(root,model_root,font_root,tsv_config,scope='synthetic'):
    require(scope=='synthetic','historical OCR and certification remain held; no benchmark invocation')
    root=secure_path(root);require(root!=REPO and REPO not in root.parents,'private benchmark workspace must be outside repository')
    # Validate exact bytes before any engine subprocess. Copy checked bytes into a
    # private temp directory, not a mutable model path or user-supplied image.
    models={m:verified_model_bytes(model_root,m) for m in MODELS};fonts={}
    for key,(name,sha) in FONTS.items():
        raw=read_bounded(Path(font_root)/name,MODEL_CAP);require(digest(raw)==sha,'font hash mismatch');fonts[key]=raw
    config=read_bounded(tsv_config,65536);require(digest(config)==TSV_SHA,'TSV configuration hash mismatch')
    require(features.check('raqm'),'RAQM shaping unavailable');exe=shutil.which('tesseract');require(exe,'local tesseract missing')
    exe=Path(exe).resolve();engine_sha=digest(read_bounded(exe,64*1024*1024))
    ver=subprocess.run([str(exe),'--version'],capture_output=True,check=True,text=True,timeout=10).stdout.splitlines()[0]
    root.mkdir(parents=True,exist_ok=True,mode=0o700);rows=[]
    with tempfile.TemporaryDirectory(dir=root) as temp:
        td=Path(temp);cfg=td/'tsv';cfg.write_bytes(config)
        for name,raw in models.items():
            p=td/name;p.mkdir(mode=0o700);(p/'sin.traineddata').write_bytes(raw)
        for name,raw in fonts.items():
            font=ImageFont.truetype(io.BytesIO(raw),48,layout_engine=ImageFont.Layout.RAQM)
            for i,reference in enumerate(FIXTURES):
                box=font.getbbox(reference);w=box[2]-box[0]+60;h=box[3]-box[1]+60
                im=Image.new('L',(w,h),255);ImageDraw.Draw(im).text((30-box[0],30-box[1]),reference,font=font,fill=0)
                for quality,view in [('clean48',im),('lowres24blur',im.resize((w//2,h//2),Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(.55)))]:
                    image=td/'control.png';view.save(image,dpi=(300,300))
                    for model in MODELS:
                        cmd=[str(exe),str(image),'stdout','--tessdata-dir',str(td/model),'-l','sin','--oem','1','--psm','7',str(cfg)]
                        start=time.perf_counter_ns();p=subprocess.run(cmd,capture_output=True,encoding='utf-8',timeout=45,env={**os.environ,'OMP_THREAD_LIMIT':'1'});ms=(time.perf_counter_ns()-start)//1000000
                        require(p.returncode==0 and len(p.stdout.encode())<=1024*1024,'OCR failed/output bound exceeded')
                        text,scores=parse_tsv(p.stdout,p.stderr);a,b=normalized(reference),normalized(text)
                        rows.append(dict(model=model,model_sha256=digest(models[model]),font=name,quality=quality,fixture=i,split='development' if i<4 else 'held',image_sha256=digest(image.read_bytes()),gold_sha256=digest(a.encode()),output_sha256=digest(text.encode()),gold_chars=len(a),gold_words=len(a.split()),char_edits=distance(a,b),word_edits=distance(a.split(),b.split()),wall_ms=ms,mean_word_confidence=round(statistics.mean(scores),3) if scores else None,empty_output=not bool(text)))
    groups=[]
    for model in MODELS:
        for quality in ('clean48','lowres24blur'):
            for split in ('development','held'):
                rs=[r for r in rows if (r['model'],r['quality'],r['split'])==(model,quality,split)]
                c,w=sum(r['char_edits'] for r in rs),sum(r['word_edits'] for r in rs);n,k=sum(r['gold_chars'] for r in rs),sum(r['gold_words'] for r in rs)
                groups.append(dict(model=model,quality=quality,split=split,recognitions=len(rs),char_edits=c,gold_chars=n,word_edits=w,gold_words=k,cer=c/n,wer=w/k,median_ms=statistics.median(r['wall_ms'] for r in rs),empty_outputs=sum(r['empty_output'] for r in rs)))
    return dict(status='synthetic_control_only',engine=ver,engine_sha256=engine_sha,model_manifest_sha256=MANIFEST_SHA,metrics=rows,summary=groups,historical_ocr='held',historical_certified=0)
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True);p.add_argument('--model-root',type=Path,required=True,help='Already obtained immutable model and rights files; no download')
    p.add_argument('--font-root',type=Path,required=True);p.add_argument('--tsv-config',type=Path,required=True);a=p.parse_args(argv)
    try:print(json.dumps(run_benchmark(a.root,a.model_root,a.font_root,a.tsv_config),ensure_ascii=False,indent=2));return 0
    except Held as e:print(json.dumps({'status':'held','reason':str(e),'historical_certified':0}));return 2
    except (OSError,ValueError,KeyError,subprocess.SubprocessError):
        print(json.dumps({'status':'held','reason':'local benchmark prerequisite or instrumentation failed','historical_certified':0}));return 2
if __name__=='__main__':raise SystemExit(main())

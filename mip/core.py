"""Immutable local evidence store; no network acquisition or publication capability."""
from __future__ import annotations
import hashlib, json, os, re, sqlite3, tempfile, time, unicodedata, shutil, subprocess, warnings, html, difflib
from pathlib import Path
from datetime import datetime, timezone
from PIL import Image
from . import __version__
IMAGE_MAX=32*1024*1024; PIXEL_MAX=65_536_000; META_MAX=4*1024*1024; RECORD_MAX=1024*1024; OCR_TIMEOUT=120
ACTIONS={'view','download','process','derive','train','redistribute','text_export'}
GENRES={'canonical_witness','printed_canonical_edition','chronicle','commentary','subcommentary','translation','paraphrase','later_exposition','unknown','synthetic'}
class Held(ValueError): pass

def require(condition, reason):
    if not condition: raise Held(reason)
def now(): return datetime.now(timezone.utc).isoformat()
def digest(data): return hashlib.sha256(data).hexdigest()
def canon(data):
    def check(v):
        if isinstance(v,float): raise Held('floating point not allowed; use decimal string or integer')
        if isinstance(v,dict):
            require(all(isinstance(k,str) for k in v),'JSON string keys required')
            for x in v.values():check(x)
        elif isinstance(v,list):
            for x in v:check(x)
        else:require(v is None or isinstance(v,(str,int,bool)),'invalid JSON value')
    check(data);return (json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('utf-8')
def strict_load(raw):
    require(len(raw)<=META_MAX,'metadata capacity')
    def pairs(p):
        d={}
        for k,v in p:require(k not in d,'duplicate JSON key');d[k]=v
        return d
    try: return json.loads(raw,object_pairs_hook=pairs,parse_float=lambda _: (_ for _ in ()).throw(Held('float JSON not allowed')),parse_constant=lambda _: (_ for _ in ()).throw(Held('non-finite JSON')))
    except (UnicodeError,json.JSONDecodeError) as e:raise Held('invalid JSON') from e
def valid_id(s):return isinstance(s,str) and re.fullmatch(r'[a-z0-9][a-z0-9_.:-]{0,119}',s) is not None
def secure_path(path):
    p=Path(path).absolute()
    for part in (p,*p.parents):require(not part.is_symlink(),'symlink disallowed')
    return p

def read_bounded(path,cap):
    p=secure_path(path);require(p.is_file(),'source file missing');require(p.stat().st_size<=cap,'byte capacity')
    with p.open('rb') as f:b=f.read(cap+1)
    require(len(b)<=cap,'byte capacity');return b

def image_info(data):
    require(len(data)<=IMAGE_MAX,'image byte capacity');import io
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error',Image.DecompressionBombWarning)
            with Image.open(io.BytesIO(data)) as im:
                require(im.format in ('PNG','JPEG'),'image format not supported')
                w,h=im.size;require(w>0 and h>0 and w*h<=PIXEL_MAX,'decoded pixel capacity')
                require(getattr(im,'n_frames',1)==1,'animated image not supported');fmt=im.format
            with Image.open(io.BytesIO(data)) as im:im.verify()
            with Image.open(io.BytesIO(data)) as im:require(im.getexif().get(274,1)==1,'EXIF orientation not supported');im.load()
    except (OSError,Image.DecompressionBombError,Image.DecompressionBombWarning,SyntaxError,ValueError,RuntimeError) as e:
        if isinstance(e,Held):raise
        raise Held('invalid or unsafe image') from e
    return w,h,fmt

def bbox(box,w,h):
    require(isinstance(box,list) and len(box)==4 and all(type(n)==int for n in box),'integer xywh required')
    x,y,a,b=box;require(x>=0 and y>=0 and a>0 and b>0 and x+a<=w and y+b<=h,'region out of image bounds');return box

def inside(inner,outer):
    x,y,w,h=inner;X,Y,W,H=outer;return x>=X and y>=Y and x+w<=X+W and y+h<=Y+H

class Store:
    def __init__(self,root):
        self.root=secure_path(root);self.root.mkdir(parents=True,exist_ok=True,mode=0o700);require(self.root.is_dir(),'root not directory')
        marker=secure_path(self.root/'.mip-local-root');require(not any(self.root.iterdir()) or marker.is_file(),'existing directory is not dedicated MIP workspace')
        if not marker.exists():marker.write_text('MIP private workspace v0.1\n');os.chmod(marker,0o600)
        require(marker.read_text()=='MIP private workspace v0.1\n','workspace marker mismatch');os.chmod(self.root,0o700)
        self.blobs=secure_path(self.root/'blobs');self.blobs.mkdir(exist_ok=True,mode=0o700)
        db=secure_path(self.root/'ledger.sqlite3');self.db=sqlite3.connect(db,timeout=5);os.chmod(db,0o600)
        self.db.execute('PRAGMA journal_mode=WAL');self.db.execute('PRAGMA foreign_keys=ON');self.db.execute('PRAGMA synchronous=FULL')
        self.db.execute('CREATE TABLE IF NOT EXISTS records(kind TEXT NOT NULL,id TEXT NOT NULL,body BLOB NOT NULL,sha TEXT NOT NULL,PRIMARY KEY(kind,id))');self.db.commit()
    def close(self):self.db.close()
    def put_blob(self,data):
        require(shutil.disk_usage(self.root).free>=len(data)*3+1024*1024,'insufficient disk headroom');sha=digest(data);p=secure_path(self.blobs/sha)
        if p.exists(): require(digest(read_bounded(p,max(IMAGE_MAX,META_MAX)))==sha,'existing blob hash mismatch');return sha
        fd,tmp=tempfile.mkstemp(dir=self.blobs,prefix='.tmp-');tmp=Path(tmp)
        try:
            with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
            require(digest(tmp.read_bytes())==sha,'temporary blob digest');os.replace(tmp,p);os.chmod(p,0o600)
            dirfd=os.open(self.blobs,os.O_RDONLY);os.fsync(dirfd);os.close(dirfd)
        finally:
            if tmp.exists():tmp.unlink()
        return sha
    def blob(self,sha):
        require(isinstance(sha,str) and re.fullmatch('[a-f0-9]{64}',sha),'invalid blob hash');data=read_bounded(self.blobs/sha,max(IMAGE_MAX,META_MAX));require(digest(data)==sha,'blob digest mismatch');return data
    def put(self,kind,id,body):
        require(valid_id(id),'invalid record id');raw=canon(body);require(len(raw)<=RECORD_MAX,'record capacity');sha=digest(raw)
        old=self.db.execute('SELECT sha FROM records WHERE kind=? AND id=?',(kind,id)).fetchone()
        if old:require(old[0]==sha,'immutable record conflict');return sha
        self.db.execute('INSERT INTO records VALUES (?,?,?,?)',(kind,id,raw,sha));return sha
    def get(self,kind,id):
        row=self.db.execute('SELECT body,sha FROM records WHERE kind=? AND id=?',(kind,id)).fetchone();require(row is not None,f'missing {kind} record')
        body,sha=row;require(digest(body)==sha,'record integrity mismatch');record=strict_load(body);require(canon(record)==body,'noncanonical stored record');return record,sha
    def all(self,kind):return [(id,*self.get(kind,id)) for id, in self.db.execute('SELECT id FROM records WHERE kind=? ORDER BY id',(kind,))]
    def latest_rights(self,asset):
        rows=[(r['version'],id,r,sha) for id,r,sha in self.all('rights') if r['asset_id']==asset];require(rows,'rights not registered')
        v,id,r,sha=max(rows,key=lambda x:x[0]);return r,sha
    def allowed(self,asset,action):
        require(action in ACTIONS,'unknown right');r,sha=self.latest_rights(asset);require(r['actions'].get(action)=='allowed',f'rights held: {action}');return sha
    def import_image(self,manifest,image_path,evidence_paths):
        """Exact bounded local file import. No network requests. Rights per action, source representation only."""
        req={'asset_id','scope','object_id','work_id','witness_id','genre','language','script','shelfmark','source_url','retrieved_utc','image_sha256','image_bytes','dimensions','rights','surfaces','evidence'}
        require(set(manifest)==req,'source manifest fields invalid');m=manifest
        require(m['scope'] in ('synthetic','historical'),'scope invalid');require(m['genre'] in GENRES,'genre invalid');require((m['scope']=='synthetic')==(m['genre']=='synthetic'),'synthetic genre mismatch')
        require(all(valid_id(m[k]) for k in ('asset_id','object_id','work_id','witness_id')),'source ids invalid')
        require(isinstance(m['shelfmark'],str) and m['shelfmark'],'shelfmark missing');require(m['language'] in ('pi','si','und','en') and m['script'] in ('Sinh','Latn','und'),'unsupported language/script')
        require(isinstance(m['retrieved_utc'],str) and bool(m['retrieved_utc']),'retrieval timestamp missing')
        if m['scope']=='historical':require(isinstance(m['source_url'],str) and m['source_url'].startswith('https://'),'historical source URL required')
        else:require(m['source_url']=='synthetic:generated','synthetic source marker required')
        r=m['rights'];require(set(r)=={'licence','authority','attribution','actions','policy_version'},'rights shape');require(all(isinstance(r[k],str) and r[k] for k in ('licence','authority','attribution','policy_version')),'rights evidence fields missing')
        require(set(r['actions'])==ACTIONS and set(r['actions'].values())<= {'allowed','denied','unknown'},'rights actions invalid');require(r['actions']['download']=='allowed' and r['actions']['process']=='allowed','import rights held')
        require(isinstance(m['evidence'],list) and len(m['evidence'])>=1,'rights/catalogue evidence missing');provided={};roles=set(); evidence_payload=[]
        for e in m['evidence']:
            require(set(e)=={'id','role','source_url','retrieved_utc','sha256','bytes'} and valid_id(e['id']),'evidence shape');require(e['id'] not in provided,'duplicate evidence id');roles.add(e['role']);require(e['id'] in evidence_paths,'missing captured evidence file');b=read_bounded(evidence_paths[e['id']],META_MAX);require(len(b)==e['bytes'] and digest(b)==e['sha256'],'captured evidence mismatch');provided[e['id']]=b;evidence_payload.append(e)
        require(set(evidence_paths)==set(provided),'unexpected evidence file');require(m['scope']=='synthetic' or {'catalogue','rights'}<=roles,'historical catalogue/rights evidence required')
        data=read_bounded(image_path,IMAGE_MAX);require(len(data)==m['image_bytes'] and digest(data)==m['image_sha256'],'source bytes/hash mismatch');w,h,fmt=image_info(data);require([w,h]==m['dimensions'],'representation dimensions mismatch')
        require(isinstance(m['surfaces'],list) and len(m['surfaces'])>0,'surface list required');seen=set()
        for s in m['surfaces']:
            require(set(s)=={'surface_id','native_label','side','order','extent','mapping_status'},'surface shape');require(valid_id(s['surface_id']) and s['surface_id'] not in seen,'surface id invalid/duplicate');seen.add(s['surface_id']);require(s['side'] in ('r','v','combined','unknown'),'surface side invalid');require(type(s['order'])==int and s['order']>=0,'surface order invalid');require(s['mapping_status'] in ('fixture','confirmed','pending'),'mapping status invalid');require(isinstance(s['native_label'],str) and bool(s['native_label']),'native label missing');bbox(s['extent'],w,h)
            if m['scope']=='historical':require(s['mapping_status']=='pending','real surface mapping requires separately authorized human review')
        with self.db:
            for e in evidence_payload:self.put_blob(provided[e['id']]);self.put('capture',e['id'],e)
            self.put_blob(data);self.put('object',m['object_id'],{'id':m['object_id'],'shelfmark':m['shelfmark'],'scope':m['scope']});self.put('work',m['work_id'],{'id':m['work_id'],'genre':m['genre'],'scope':m['scope']});self.put('witness',m['witness_id'],{'id':m['witness_id'],'object_id':m['object_id'],'work_id':m['work_id'],'language':m['language'],'script':m['script'],'scope':m['scope']})
            self.put('asset',m['asset_id'],{k:m[k] for k in ('asset_id','scope','object_id','work_id','witness_id','source_url','retrieved_utc','image_sha256','image_bytes','dimensions')}|{'format':fmt,'capture_ids':list(provided),'surface_ids':sorted(seen)})
            self.put('rights',m['asset_id']+'.rights.1',r|{'asset_id':m['asset_id'],'version':1,'capture_ids':list(provided)})
            for s in m['surfaces']:self.put('surface',s['surface_id'],s|{'asset_id':m['asset_id'],'object_id':m['object_id'],'witness_id':m['witness_id']})
        return m['asset_id']
    def restrict_right(self,asset,action):
        r,sha=self.latest_rights(asset);require(action in ACTIONS,'unknown right');r['actions'][action]='denied';r['version']+=1
        with self.db:self.put('rights',asset+'.rights.'+str(r['version']),r)
    def region(self,id,surface_id,box):
        s,ss=self.get('surface',surface_id);a,as_=self.get('asset',s['asset_id']);self.allowed(a['asset_id'],'derive');bbox(box,*a['dimensions']);require(inside(box,s['extent']),'outside surface extent')
        with self.db:self.put('region',id,{'id':id,'surface_id':surface_id,'surface_digest':ss,'asset_id':a['asset_id'],'source_sha256':a['image_sha256'],'xywh':box,'coordinate_space':'acquired_representation_px','mapping_status':s['mapping_status']})
        return id
    def candidate(self,id,region,text,actor,method,uncertainty=None,parent=None,layer='machine_candidate',run=None):
        r,rd=self.get('region',region);asset,_=self.get('asset',r['asset_id']);rights=self.allowed(r['asset_id'],'process');require(isinstance(text,str) and len(text.encode())<RECORD_MAX//2,'candidate text size');require(valid_id(actor),'actor id');require(layer in ('machine_candidate','diplomatic_candidate','normalized_comparison'),'unauthorized reading layer')
        require(method in ('synthetic_control','tesseract','human_proposed_correction','human_transcription','nfc_overlay'),'candidate method invalid')
        if method=='tesseract':
            require(run is not None,'OCR run receipt required');rr,_=self.get('run',run);require(rr['status']=='succeeded' and rr['region_id']==region and rr['source_sha256']==r['source_sha256'] and rr['text_sha256']==digest(text.encode()),'OCR run receipt mismatch')
        else:require(run is None,'non-OCR candidate cannot claim engine run')
        if asset['scope']=='historical':require(not actor.startswith('sim-'),'synthetic actor cannot author historical candidate')
        require(asset['scope']=='synthetic' or method!='synthetic_control','synthetic candidate cannot enter historical scope')
        require((method,layer) in [('synthetic_control','machine_candidate'),('tesseract','machine_candidate'),('human_proposed_correction','diplomatic_candidate'),('human_transcription','diplomatic_candidate'),('nfc_overlay','normalized_comparison')],'method/layer mismatch')
        u=uncertainty or []
        for span in u: require(set(span)=={'span','reason'} and isinstance(span['reason'],str) and isinstance(span['span'],list) and len(span['span'])==2 and all(type(i)==int for i in span['span']) and 0<=span['span'][0]<span['span'][1]<=len(text),'invalid half-open uncertainty span')
        pd=None
        if parent:
            p,pd=self.get('reading',parent);require(p['region_id']==region,'parent region mismatch')
            if layer=='normalized_comparison':require(text==unicodedata.normalize('NFC',p['text']),'normalization overlay mismatch');require(not p['uncertainty'] or u==p['uncertainty'] and len(text)==len(p['text']),'uncertainty offset mapping required')
        require((layer=='machine_candidate' and parent is None) or (method=='human_transcription' and parent is None) or (layer!='machine_candidate' and method!='human_transcription' and parent is not None),'parent lineage required')
        with self.db:
            return self.put('reading',id,{'id':id,'scope':asset['scope'],'region_id':region,'region_digest':rd,'source_sha256':r['source_sha256'],'rights_digest':rights,'actor':actor,'method':method,'layer':layer,'text':text,'text_sha256':digest(text.encode()),'uncertainty':u,'parent':parent,'parent_digest':pd,'run':run})
    def review(self,id,reading,expected_digest,actor,decision):
        read,sha=self.get('reading',reading);require(read['scope']=='synthetic','real human approval not implemented; held');require(valid_id(actor) and actor!=read['actor'] and actor.startswith('sim-reviewer-'),'synthetic reviewer role required; self/model denied');require(decision in ('accept','reject','abstain'),'invalid review');require(sha==expected_digest,'stale reading digest');r,rd=self.get('region',read['region_id']);rights=self.allowed(r['asset_id'],'process');require(rights==read['rights_digest'],'rights version changed');require(rd==read['region_digest'],'region changed');require(not read['uncertainty'] or decision!='accept','uncertain reading cannot be accepted')
        require(read['layer']=='diplomatic_candidate' or decision!='accept','only corrected synthetic candidate can be accepted')
        with self.db:return self.put('review',id,{'id':id,'scope':'synthetic','reading_id':reading,'reading_digest':sha,'actor':actor,'identity_assurance':'simulated_not_authenticated','decision':decision,'rights_digest':rights,'source_sha256':read['source_sha256'],'region_digest':rd})
    def approved(self,reading):
        r,sha=self.get('reading',reading);region,rd=self.get('region',r['region_id']);current=self.allowed(region['asset_id'],'process');events=[e for _,e,_ in self.all('review') if e['reading_id']==reading]
        require(r['scope']=='synthetic' and events and all(e['decision']=='accept' and e['reading_digest']==sha and e['rights_digest']==current and e['region_digest']==rd and e['actor']!=r['actor'] for e in events),'reading not approved or held');return r,sha,events
    def align(self,id,left,right):
        require(isinstance(left,list) and isinstance(right,list) and left and right and len(left)<=32 and len(right)<=32,'bounded range list required');require(len(set(left))==len(left) and len(set(right))==len(right) and not set(left)&set(right),'repeated/overlapping reading ids')
        l=[self.approved(x) for x in left];rr=[self.approved(x) for x in right];lt=' '.join(x[0]['text'] for x in l);rt=' '.join(x[0]['text'] for x in rr)
        def side_records(rows):return [{'id':x[0]['id'],'digest':x[1]} for x in rows]
        card=('1:1' if len(left)==len(right)==1 else 'N:1' if len(right)==1 else '1:N' if len(left)==1 else 'N:N')
        diffs=[]
        for op,a,b,c,d in difflib.SequenceMatcher(None,lt,rt,autojunk=False).get_opcodes():
            if op!='equal':diffs.append({'operation':op,'left_span':[a,b],'right_span':[c,d],'classification':'unreviewed_text_difference'})
        with self.db:self.put('alignment',id,{'id':id,'scope':'synthetic','status':'candidate','left':side_records(l),'right':side_records(rr),'cardinality':card,'method':'ordered-codepoint-diff-v1','diffs':diffs,'interpretation':'candidate_only_not_a_verified_variant'})
        return id
    def ocr(self,region,id,lang='sin'):
        """Actual local Tesseract baseline if installed, otherwise explicit held; no fallback."""
        r,rd=self.get('region',region);asset,_=self.get('asset',r['asset_id']);self.allowed(r['asset_id'],'process');require(lang in ('sin','eng'),'baseline language unsupported');require(asset['scope']=='synthetic' or lang=='sin','historical baseline requires Sinhala-script model; no fallback');exe=shutil.which('tesseract')
        if self.db.execute('SELECT 1 FROM records WHERE kind=? AND id=?',('run',id)).fetchone():
            prev,_=self.get('run',id);require(prev['region_id']==region and prev['source_sha256']==r['source_sha256'] and prev['language']==lang,'run id conflict')
            if prev['status']=='succeeded':
                self.get('reading',id+'.candidate');return {'status':'succeeded','candidate_id':id+'.candidate','elapsed_ms':prev['elapsed_ms'],'reused':True}
            return {'status':'held','reason':prev['reason'],'reused':True}
        def hold(reason):
            with self.db:self.put('run',id,{'id':id,'scope':asset['scope'],'region_id':region,'source_sha256':r['source_sha256'],'engine':'tesseract','language':lang,'status':'held','reason':reason})
            return {'status':'held','reason':reason}
        if not exe:return hold('tesseract_missing')
        proc=subprocess.run([exe,'--list-langs'],capture_output=True,text=True,timeout=15);langs=proc.stdout.splitlines()
        if lang not in [x.strip() for x in langs]:return hold('requested_language_model_unavailable')
        # No inference on historical image with an unlicensed/unpinned model; separately reviewed model adapter deferred.
        if asset['scope']=='historical':return hold('historical_model_rights_and_pin_not_authorized')
        header=next((x for x in langs if 'available languages in' in x),'');match=re.search(r'"([^\"]+)"',header);model_dir=Path(match.group(1)) if match else Path('/usr/share/tesseract-ocr/5/tessdata');model=model_dir/(lang+'.traineddata')
        if not model.is_file():return hold('model_file_not_resolved')
        # model executable may be a distribution symlink; capture actual resolved binary hash.
        modelsha=digest(model.read_bytes());exesha=digest(Path(exe).resolve().read_bytes());ver=subprocess.run([exe,'--version'],capture_output=True,text=True,timeout=10).stdout.splitlines()[0];import io
        data=self.blob(asset['image_sha256']);start=time.monotonic_ns();x,y,w,h=r['xywh']
        with tempfile.TemporaryDirectory(dir=self.root) as td:
            crop=Path(td)/'crop.png'
            with Image.open(io.BytesIO(data)) as im:im.crop((x,y,x+w,y+h)).save(crop)
            csha=digest(crop.read_bytes());env=dict(os.environ,OMP_THREAD_LIMIT='1')
            try:p=subprocess.run([exe,str(crop),'stdout','-l',lang,'--oem','1','--psm','7'],capture_output=True,timeout=OCR_TIMEOUT,env=env)
            except subprocess.TimeoutExpired:return hold('processing_timeout')
            if p.returncode or len(p.stdout)>RECORD_MAX//2:return hold('engine_failed_or_output_capacity')
            try:text=p.stdout.decode('utf-8')
            except UnicodeError:return hold('engine_output_not_utf8')
        elapsed=(time.monotonic_ns()-start)//1_000_000
        with self.db:self.put('run',id,{'id':id,'scope':'synthetic','region_id':region,'source_sha256':r['source_sha256'],'engine':'tesseract','version':ver,'engine_sha256':exesha,'model_sha256':modelsha,'language':lang,'parameters':['--oem','1','--psm','7','OMP_THREAD_LIMIT=1'],'crop_sha256':csha,'elapsed_ms':elapsed,'status':'succeeded','text_sha256':digest(text.encode())})
        self.candidate(id+'.candidate',region,text,'engine-tesseract','tesseract',run=id)
        return {'status':'succeeded','candidate_id':id+'.candidate','elapsed_ms':elapsed,'engine':ver,'model_sha256':modelsha}
    def verify(self):
        records=0;asset_count=0
        for kind,id in self.db.execute('SELECT kind,id FROM records ORDER BY kind,id'):
            t,sha=self.get(kind,id);records+=1
            if kind=='asset':
                asset_count+=1;raw=self.blob(t['image_sha256']);require(len(raw)==t['image_bytes'],'asset bytes mismatch');require(list(image_info(raw)[:2])==t['dimensions'],'asset geometry drift');self.get('object',t['object_id']);self.get('work',t['work_id']);self.get('witness',t['witness_id'])
                for cid in t['capture_ids']:self.get('capture',cid)
                for sid in t['surface_ids']:self.get('surface',sid)
            elif kind=='capture':require(len(self.blob(t['sha256']))==t['bytes'],'capture bytes drift')
            elif kind=='surface':a,_=self.get('asset',t['asset_id']);bbox(t['extent'],*a['dimensions'])
            elif kind=='region':s,sh=self.get('surface',t['surface_id']);a,_=self.get('asset',t['asset_id']);require(sh==t['surface_digest'] and a['image_sha256']==t['source_sha256'],'region lineage drift');bbox(t['xywh'],*a['dimensions']);require(inside(t['xywh'],s['extent']),'region extent drift')
            elif kind=='reading':
                r,rd=self.get('region',t['region_id']);require(rd==t['region_digest'] and r['source_sha256']==t['source_sha256'] and digest(t['text'].encode())==t['text_sha256'],'reading lineage drift')
                if t['parent']:
                    par,pd=self.get('reading',t['parent']);require(pd==t['parent_digest'] and par['region_id']==t['region_id'],'reading parent drift')
                if t['run']:
                    run,_=self.get('run',t['run']);require(run['status']=='succeeded' and run['text_sha256']==t['text_sha256'],'OCR run receipt drift')
            elif kind=='witness':self.get('object',t['object_id']);self.get('work',t['work_id'])
            elif kind=='rights':
                self.get('asset',t['asset_id']);require(set(t['actions'])==ACTIONS,'rights actions drift')
                for cid in t['capture_ids']:self.get('capture',cid)
            elif kind=='run':
                r,_=self.get('region',t['region_id']);require(r['source_sha256']==t['source_sha256'],'run source drift')
            elif kind=='review':r,rd=self.get('reading',t['reading_id']);require(rd==t['reading_digest'] and r['scope']==t['scope']=='synthetic' and t['actor']!=r['actor'] and t['identity_assurance']=='simulated_not_authenticated','review scope drift')
            elif kind=='alignment':
                for ref in t['left']+t['right']:r,rd=self.get('reading',ref['id']);require(rd==ref['digest'],'alignment lineage drift')
        return {'status':'passed','records':records,'assets':asset_count,'scope':'local_integrity_only_not_scholarly_validation'}
    def export(self,path,reading_ids,alignment_ids=()):
        """Explicit synthetic-only local profile. No originals, real records, or private paths."""
        self.verify();require(reading_ids and len(reading_ids)<=100 and len(set(reading_ids))==len(reading_ids),'bounded unique export selection required');rows=[]
        for id in reading_ids:
            r,sha,events=self.approved(id);reg,_=self.get('region',r['region_id']);self.allowed(reg['asset_id'],'text_export');require(r['scope']=='synthetic','real export prohibited');rows.append({'reading_id':id,'reading_sha256':sha,'synthetic_text':r['text'],'status':'simulated_review_accepted','source_sha256':r['source_sha256'],'region_xywh':reg['xywh'],'review_status':'simulated_not_authenticated'})
        aligns=[];require(len(alignment_ids)<=100 and len(set(alignment_ids))==len(alignment_ids),'bounded unique alignment selection required')
        for aid in alignment_ids:
            a,ad=self.get('alignment',aid);require(a['scope']=='synthetic' and a['status']=='candidate','alignment scope invalid');refs=[r['id'] for r in a['left']+a['right']];require(set(refs)<=set(reading_ids),'alignment references omitted from export');
            for rid in refs:self.approved(rid)
            aligns.append({'alignment_id':aid,'sha256':ad,'status':'candidate_not_approved','cardinality':a['cardinality'],'left':a['left'],'right':a['right'],'diffs':a['diffs']})
        out={'schema_version':'0.1.0','profile':'synthetic_test_only_not_historical','readings':rows,'alignment_candidates':aligns,'limitations':['No historical, manuscript, scholarly or external review certification.','Local-only demonstration; no original images or source paths.']};raw=canon(out);p=secure_path(path);require(p.is_absolute() and self.root in p.parents,'export must remain within private root');p.parent.mkdir(parents=True,exist_ok=True,mode=0o700);require(not p.exists(),'immutable output already exists');fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        with os.fdopen(fd,'wb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
        return {'bytes':len(raw),'sha256':digest(raw),'profile':out['profile'],'rows':len(rows)}
    def dashboard(self):
        """Local static receipt summary. Originals remain in private CAS; not public build."""
        cards=[]
        for id,a,_ in self.all('asset'):
            # file URI confined to same private workspace. No image bytes copied.
            try:self.allowed(id,'view')
            except Held:cards.append('<section><p>Source viewing held by rights policy.</p></section>');continue
            image=(self.blobs/a['image_sha256']).as_uri();cards.append(f'<section><h2>{html.escape(id)}</h2><p>{html.escape(a["scope"])} · original acquired representation</p><img alt="Local source image" src="{html.escape(image,quote=True)}"><p>{a["image_sha256"]}</p></section>')
        rows=[]
        for id,r,sha in self.all('reading'):
            region,_=self.get('region',r['region_id'])
            try:self.allowed(region['asset_id'],'view')
            except Held:continue
            state='candidate only';
            try:self.approved(id);state='synthetic simulated review accepted'
            except Held:pass
            rows.append(f'<tr><th>{html.escape(id)}</th><td>{html.escape(r["layer"])}</td><td>{html.escape(state)}</td><td lang="und">{html.escape(r["text"])}</td></tr>')
        doc='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src file:; style-src \'unsafe-inline\';"><title>Manuscript evidence desk — local</title><style>body{font-family:system-ui;background:#fbf5e8;color:#26231d;margin:1rem;line-height:1.65}main{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1rem}img{max-width:100%;height:auto;display:block}table{width:100%;border-collapse:collapse;overflow-wrap:anywhere}td,th{border:1px solid #716653;text-align:left;padding:.4rem}p{overflow-wrap:anywhere}@media(max-width:700px){main{display:block}}</style><h1>Local manuscript evidence desk</h1><p>Private local preview only. Synthetic simulation is not scholarly review. Historical readings remain unapproved.</p><main><div>'+''.join(cards)+'</div><div><h2>Readings and state</h2><table><thead><tr><th>ID</th><th>Layer</th><th>Review</th><th>Text</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></div></main></html>'
        p=secure_path(self.root/'dashboard.html');p.write_text(doc,encoding='utf-8');os.chmod(p,0o600);return p

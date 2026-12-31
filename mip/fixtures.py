"""Generated synthetic controls only; never historic manuscripts."""
from pathlib import Path
from PIL import Image, ImageDraw
from .core import ACTIONS, digest, canon

def fixture_inputs(root,variant="a"):
    root=Path(root);root.mkdir(parents=True,exist_ok=True,mode=0o700)
    ev=root/'fixture-evidence.json';ev.write_bytes(canon({'notice':'Synthetic image drawn locally for tests; not a historical artifact.','rights':'synthetic demonstration local only'}));b=ev.read_bytes()
    im=root/('fixture-'+variant+'.png');img=Image.new('RGB',(800,220),'#fffdf0');dr=ImageDraw.Draw(img)
    if variant=='a':dr.text((30,30),'dhamma practice',fill='black',font_size=48);dr.text((30,145),'synthetic control',fill='black',font_size=34)
    else:dr.text((30,145),'dhamma',fill='black',font_size=42);dr.text((430,145),'practise',fill='black',font_size=42)
    img.save(im);raw=im.read_bytes()
    m={'asset_id':'fixture-asset','scope':'synthetic','object_id':'fixture-object','work_id':'fixture-work','witness_id':'fixture-witness','genre':'synthetic','language':'pi','script':'Latn','shelfmark':'Synthetic two-surface control','source_url':'synthetic:generated','retrieved_utc':'2026-12-31T00:00:00Z','image_sha256':digest(raw),'image_bytes':len(raw),'dimensions':[800,220],'rights':{'licence':'synthetic_test_only','authority':'local deterministic fixture generator','attribution':'Synthetic fixture, no historical claim','actions':{a:('allowed' if a in ('view','download','process','derive','text_export') else 'denied') for a in ACTIONS},'policy_version':'fixture-v1'},'surfaces':[{'surface_id':'fixture-surface-a','native_label':'fixture-a','side':'r','order':0,'extent':[0,0,800,110],'mapping_status':'fixture'},{'surface_id':'fixture-surface-b','native_label':'fixture-b','side':'v','order':1,'extent':[0,110,800,110],'mapping_status':'fixture'}],'evidence':[{'id':'fixture-authority','role':'synthetic','source_url':'synthetic:generated','retrieved_utc':'2026-12-31T00:00:00Z','sha256':digest(b),'bytes':len(b)}]}
    if variant=='b':
        for key in ('asset_id','object_id','work_id','witness_id'):m[key]+='-b'
        m['work_id']='fixture-work'
        for surf in m['surfaces']:surf['surface_id']+='-b'
    return m,im,{'fixture-authority':ev}

def demo(store,run_ocr=False):
    m,image,ev=fixture_inputs(store.root/'fixture-inputs');store.import_image(m,image,ev)
    m,image,ev=fixture_inputs(store.root/'fixture-inputs','b');store.import_image(m,image,ev)
    for region,surface,box in [('fixture-r1','fixture-surface-a',[10,10,780,90]),('fixture-r2','fixture-surface-b-b',[10,120,350,90]),('fixture-r3','fixture-surface-b-b',[370,120,410,90])]:store.region(region,surface,box)
    for idx,region,text in [(1,'fixture-r1','dhamma practice'),(2,'fixture-r2','dhamma'),(3,'fixture-r3','practise')]:
        machine=f'fixture-candidate-{idx}';reviewed=f'fixture-correction-{idx}';store.candidate(machine,region,text+'?',actor='fixture-generator',method='synthetic_control');d=store.candidate(reviewed,region,text,actor='sim-editor-1',method='human_proposed_correction',parent=machine,layer='diplomatic_candidate');store.review(f'fixture-review-{idx}',reviewed,d,'sim-reviewer-2','accept')
    store.align('fixture-1to2',['fixture-correction-1'],['fixture-correction-2','fixture-correction-3'])
    status=store.ocr('fixture-r1','fixture-ocr-eng','eng') if run_ocr else {'status':'not_requested'}
    result=store.export(store.root/'synthetic-export.json',['fixture-correction-1','fixture-correction-2','fixture-correction-3'],['fixture-1to2']);store.dashboard();return {'verification':store.verify(),'export':result,'ocr':status,'alignment':'synthetic 1:2 candidate only'}

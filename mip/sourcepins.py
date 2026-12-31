"""Bounded, local-only import of the source investigator's exact official pins."""
import json
from pathlib import Path
from .core import require, read_bounded, META_MAX, digest, strict_load, ACTIONS
PIN_SHA='d4f509aee6d7b370a774b521c58a25fe4c4693c4e729b01d44f6995bdd2ba629'
def import_pins(store,manifest_path,pins):
    raw=read_bounded(manifest_path,META_MAX);require(digest(raw)==PIN_SHA,'official source manifest pin mismatch');m=strict_load(raw);require(m['status']=='source_evidence_only_unreviewed_transcription','wrong source review status')
    receipts={r['id']:r for r in m['http_receipts']};require(len(receipts)==12,'source receipt count');pins=Path(pins)
    suffix={'asu3970-catalogue':'.html','asu4006-catalogue':'.html','asu3970-tei':'.xml','asu4006-tei':'.xml','openn-readme':'.html','openn-technical':'.html','wellcome-catalogue':'.json','wellcome-guide':'.html','wellcome-info':'.json','asu3970-image':'.jpg','asu4006-image':'.jpg','wellcome-image':'.jpg'}
    for key,r in receipts.items():
        require(key in suffix and r['status']==200,'receipt identity/status invalid');b=read_bounded(pins/(key+suffix[key]),META_MAX);require(len(b)==r['bytes'] and digest(b)==r['sha256'],'source pin mismatch')
    out=[]
    for w in m['witnesses']:
        rid=w['image_asset_id'];a=receipts[rid];wid=w['witness_id'];op=wid.startswith('openn-');genre='chronicle' if op else 'paraphrase';rights=w['rights'];require('permitted' in rights['private_bounded_acquisition'],'bounded private acquisition held');evidence=[];paths={};ids=rights['licence_evidence_ids']+([w['iiif_info_evidence_id']] if not op else [])
        for i in ids:
            r=receipts[i];role='catalogue' if 'catalogue' in i else 'rights' if ('readme' in i or 'guide' in i) else 'source_metadata';evidence.append({'id':i,'role':role,'source_url':r['url'],'retrieved_utc':r['retrieved_utc'],'sha256':r['sha256'],'bytes':r['bytes']});paths[i]=pins/(i+suffix[i])
        manifest={'asset_id':rid,'scope':'historical','object_id':wid+'.object','work_id':'mahabodhivamsa' if op else 'dhammacakkappavattana-sannaya','witness_id':wid,'genre':genre,'language':w['language'],'script':'Sinh' if op else 'und','shelfmark':wid+' '+w['folio_group'],'source_url':a['url'],'retrieved_utc':a['retrieved_utc'],'image_sha256':a['sha256'],'image_bytes':a['bytes'],'dimensions':a['dimensions'],'rights':{'licence':rights['images'],'authority':'provider item rights assertion; see captured evidence','attribution':rights['credit'],'policy_version':'source-pins-v0.1-private-only','actions':{k:('allowed' if k in ('view','download','process','derive') else 'unknown') for k in ACTIONS}},'surfaces':[{'surface_id':rid+'.group','native_label':w['folio_group'],'side':'combined' if op else 'unknown','order':0,'extent':[0,0,*a['dimensions']],'mapping_status':'pending'}],'evidence':evidence}
        store.import_image(manifest,pins/(rid+suffix[rid]),paths)
        for r in w['regions']:store.region(rid+'.'+r['region_id'],rid+'.group',r['bbox_xywh'])
        # No assertion of which side occupies each box; sin is required, never fallback.
        region=rid+'.'+w['regions'][0]['region_id'];ocr=store.ocr(region,rid+'.baseline-sin','sin');out.append({'asset_id':rid,'genre':genre,'dimensions':a['dimensions'],'image_sha256':a['sha256'],'surface_mapping':'pending','ocr':ocr})
    return {'source_receipts_replayed':len(receipts),'images_imported':len(out),'readings_certified':0,'alignments_claimed':0,'sources':out,'verification':store.verify()}

"""Command-line entrypoint. Local workspace only; no automatic publishing."""
import argparse,json,sys
from pathlib import Path
from .core import Store,Held,strict_load,read_bounded,META_MAX
from .fixtures import demo
from .sourcepins import import_pins

def main():
 p=argparse.ArgumentParser(description='Local manuscript evidence slice — no publication');p.add_argument('--root',type=Path,required=True,help='Private workspace OUTSIDE the repository');sub=p.add_subparsers(dest='command',required=True)
 d=sub.add_parser('demo');d.add_argument('--actual-ocr',action='store_true',help='Record held legacy OCR request; use mip.ocr_benchmark for exact pinned synthetic OCR')
 s=sub.add_parser('import-pins');s.add_argument('--manifest',type=Path,required=True);s.add_argument('--pins',type=Path,required=True)
 sub.add_parser('verify');sub.add_parser('dashboard')
 c=sub.add_parser('correct',help='Create new correction candidate from local UTF-8 file (never approve)');c.add_argument('--id',required=True);c.add_argument('--parent',required=True);c.add_argument('--actor',required=True);c.add_argument('--text-file',type=Path,required=True)
 rv=sub.add_parser('review-synthetic',help='Synthetic role simulation only, never real approval');rv.add_argument('--id',required=True);rv.add_argument('--reading',required=True);rv.add_argument('--digest',required=True);rv.add_argument('--actor',required=True);rv.add_argument('--decision',choices=['accept','reject','abstain'],required=True)
 al=sub.add_parser('align-synthetic');al.add_argument('--id',required=True);al.add_argument('--left',nargs='+',required=True);al.add_argument('--right',nargs='+',required=True)
 ex=sub.add_parser('export-synthetic');ex.add_argument('--file',type=Path,required=True);ex.add_argument('--reading',nargs='+',required=True);ex.add_argument('--alignment',nargs='*',default=[])
 o=sub.add_parser('ocr');o.add_argument('--region',required=True);o.add_argument('--id',required=True);o.add_argument('--lang',default='sin')
 a=p.parse_args();store=None
 try:
  repo=Path(__file__).resolve().parents[1];root=a.root.absolute();
  if root==repo or repo in root.parents:raise Held('private workspace must be outside repository')
  store=Store(root)
  if a.command=='demo':result=demo(store,a.actual_ocr)
  elif a.command=='import-pins':result=import_pins(store,a.manifest,a.pins)
  elif a.command=='verify':result=store.verify()
  elif a.command=='dashboard':store.dashboard();result={'status':'private_local_dashboard_created'}
  elif a.command=='correct':
   parent,_=store.get('reading',a.parent);text=read_bounded(a.text_file,1024*1024).decode('utf-8');sha=store.candidate(a.id,parent['region_id'],text,a.actor,'human_proposed_correction',parent=a.parent,layer='diplomatic_candidate');result={'status':'candidate','id':a.id,'sha256':sha}
  elif a.command=='review-synthetic':result={'status':'synthetic_review_recorded','event_sha256':store.review(a.id,a.reading,a.digest,a.actor,a.decision)}
  elif a.command=='align-synthetic':result={'status':'synthetic_candidate_only','alignment_id':store.align(a.id,a.left,a.right)}
  elif a.command=='export-synthetic':result=store.export(a.file,a.reading,a.alignment)
  else:result=store.ocr(a.region,a.id,a.lang)
  print(json.dumps(result,ensure_ascii=False,indent=2));return 0
 except (Held,OSError,ValueError) as e:print(json.dumps({'status':'held','reason':str(e)},ensure_ascii=False),file=sys.stderr);return 2
 finally:
  if store:store.close()
if __name__=='__main__':raise SystemExit(main())

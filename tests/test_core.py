import copy,io,json,os,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from PIL import Image
from mip.core import Store,Held,digest,canon,strict_load,image_info,PIXEL_MAX
from mip.fixtures import fixture_inputs,demo
class EvidenceTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)/'private';self.store=Store(self.root)
  self.m,self.im,self.ev=fixture_inputs(Path(self.tmp.name)/'inputs')
 def tearDown(self):self.store.close();self.tmp.cleanup()
 def ingest(self):return self.store.import_image(self.m,self.im,self.ev)
 def reading(self,uncertainty=None):
  self.ingest();self.store.region('r1','fixture-surface-a',[0,0,800,110]);self.store.candidate('raw','r1','a?','model-fixture','synthetic_control');sha=self.store.candidate('edit','r1','a','sim-editor','human_proposed_correction',uncertainty=uncertainty,parent='raw',layer='diplomatic_candidate');return sha
 def accepted(self):
  sha=self.reading();self.store.review('ok','edit',sha,'sim-reviewer-2','accept');return sha
 def test_complete_demo(self):
  r=demo(self.store);self.assertEqual(r['export']['rows'],3);self.assertEqual(r['verification']['assets'],2);x=json.loads((self.root/'synthetic-export.json').read_text());self.assertEqual(x['profile'],'synthetic_test_only_not_historical');self.assertEqual(x['alignment_candidates'][0]['cardinality'],'1:N');self.assertEqual(x['alignment_candidates'][0]['status'],'candidate_not_approved');self.assertTrue(x['alignment_candidates'][0]['diffs']);self.assertNotIn('file://',json.dumps(x));self.assertTrue((self.root/'dashboard.html').is_file())
 def test_source_hash(self):
  self.m['image_sha256']='0'*64
  with self.assertRaisesRegex(Held,'hash mismatch'):self.ingest()
 def test_evidence_hash(self):
  self.m['evidence'][0]['sha256']='0'*64
  with self.assertRaisesRegex(Held,'evidence mismatch'):self.ingest()
 def test_dimensions(self):
  self.m['dimensions']=[1,2]
  with self.assertRaisesRegex(Held,'dimensions'):self.ingest()
 def test_rights_unknown(self):
  self.m['rights']['actions']['download']='unknown'
  with self.assertRaisesRegex(Held,'rights held'):self.ingest()
 def test_bad_genre(self):
  self.m['genre']='chronicle'
  with self.assertRaisesRegex(Held,'synthetic genre'):self.ingest()
 def test_duplicate_keys(self):
  with self.assertRaisesRegex(Held,'duplicate'):strict_load(b'{"x":1,"x":2}')
 def test_float(self):
  with self.assertRaises(Held):strict_load(b'{"x":0.1}')
  with self.assertRaises(Held):canon({'x':0.1})
 def test_invalid_image(self):
  with self.assertRaises(Held):image_info(b'not image')
 def test_pixel_cap(self):
  with patch('mip.core.PIXEL_MAX',100):
   with self.assertRaisesRegex(Held,'pixel'):image_info(self.im.read_bytes())
 def test_symlink_input(self):
  link=Path(self.tmp.name)/'link.png';link.symlink_to(self.im)
  with self.assertRaisesRegex(Held,'symlink'):self.store.import_image(self.m,link,self.ev)
 def test_surface_mapping(self):
  self.ingest();self.assertEqual(len(self.store.all('surface')),2)
  with self.assertRaisesRegex(Held,'outside surface'):self.store.region('bad','fixture-surface-a',[0,100,200,50])
 def test_out_of_bounds(self):
  self.ingest()
  with self.assertRaisesRegex(Held,'out of image'):self.store.region('bad','fixture-surface-a',[0,0,801,10])
 def test_immutable_import(self):
  self.ingest();before=self.store.verify();self.ingest();self.assertEqual(before,self.store.verify());self.m['rights']['licence']='changed'
  with self.assertRaisesRegex(Held,'immutable'):self.ingest()
 def test_stale_review(self):
  self.reading()
  with self.assertRaisesRegex(Held,'stale'):self.store.review('bad-review','edit','0'*64,'sim-reviewer-2','accept')
 def test_self_and_model_review(self):
  sha=self.reading()
  for actor in ('sim-editor','model-fixture','engine-tesseract'):
   with self.assertRaises(Held):self.store.review('bad-review','edit',sha,actor,'accept')
 def test_machine_reading_not_approved(self):
  self.reading();_,sha=self.store.get('reading','raw')
  with self.assertRaisesRegex(Held,'corrected'):self.store.review('bad','raw',sha,'sim-reviewer-2','accept')
 def test_uncertainty_hold(self):
  sha=self.reading([{'span':[0,1],'reason':'unclear fixture'}])
  with self.assertRaisesRegex(Held,'uncertain'):self.store.review('bad','edit',sha,'sim-reviewer-2','accept')
 def test_unreviewed_export(self):
  self.reading()
  with self.assertRaisesRegex(Held,'not approved'):self.store.export(self.root/'bad.json',['edit'])
 def test_rights_change_invalidates_review(self):
  sha=self.reading();self.store.restrict_right('fixture-asset','text_export')
  with self.assertRaisesRegex(Held,'rights version changed'):self.store.review('bad','edit',sha,'sim-reviewer-2','accept')
 def test_export_rights_revoke(self):
  self.accepted();self.store.restrict_right('fixture-asset','text_export')
  with self.assertRaises(Held):self.store.export(self.root/'bad.json',['edit'])
 def test_no_export_outside_root(self):
  self.accepted()
  with self.assertRaisesRegex(Held,'private root'):self.store.export(Path(self.tmp.name)/'bad.json',['edit'])
 def test_blob_tampering(self):
  self.ingest();p=self.store.blobs/self.m['image_sha256'];p.write_bytes(b'tampered')
  with self.assertRaisesRegex(Held,'digest mismatch'):self.store.verify()
 def test_record_tampering(self):
  self.ingest();self.store.db.execute("UPDATE records SET body=? WHERE kind='asset'",(b'{}\n',));self.store.db.commit()
  with self.assertRaisesRegex(Held,'record integrity'):self.store.verify()
 def test_workspace_marker(self):
  p=Path(self.tmp.name)/'not-mip';p.mkdir();(p/'keep').write_text('keep')
  with self.assertRaisesRegex(Held,'dedicated'):Store(p)
 def test_historical_review_block(self):
  self.m.update(scope='historical',genre='chronicle',source_url='https://example.invalid/source')
  for s in self.m['surfaces']:s['mapping_status']='pending'
  self.m['evidence'][0]['role']='catalogue';other=copy.deepcopy(self.m['evidence'][0]);other.update(id='rights-2',role='rights');self.m['evidence'].append(other);self.ev['rights-2']=self.ev['fixture-authority'];self.ingest();self.store.region('real-r','fixture-surface-a',[0,0,100,100])
  # Historical record cannot receive synthetic controls, even when fixture bytes are used in this negative test.
  with self.assertRaisesRegex(Held,'synthetic candidate'):self.store.candidate('bad','real-r','a','model-fixture','synthetic_control')
 def test_alignment_overlap_fail(self):
  self.accepted()
  with self.assertRaisesRegex(Held,'overlapping'):self.store.align('bad',['edit'],['edit'])
 def test_missing_sin_explicit(self):
  self.ingest();self.store.region('r1','fixture-surface-a',[0,0,800,110]);
  with patch('mip.core.shutil.which',return_value=None):r=self.store.ocr('r1','held-run','sin')
  self.assertEqual(r,{'status':'held','reason':'tesseract_missing'});self.assertEqual(len(self.store.all('reading')),0)
 def test_normalize_preserves_parent(self):
  self.ingest();self.store.region('r1','fixture-surface-a',[0,0,800,110]);src='a\u0301';self.store.candidate('raw','r1',src,'model-fixture','synthetic_control');self.store.candidate('edit','r1',src,'sim-editor','human_proposed_correction',parent='raw',layer='diplomatic_candidate');self.store.candidate('nfc','r1','á','overlay','nfc_overlay',parent='edit',layer='normalized_comparison');self.assertEqual(self.store.get('reading','edit')[0]['text'],src);self.assertEqual(self.store.get('reading','nfc')[0]['text'],'á')
 def test_script_injection_escaped(self):
  self.ingest();self.store.region('r1','fixture-surface-a',[0,0,800,110]);self.store.candidate('raw','r1','<script>alert(1)</script>','model-fixture','synthetic_control');s=self.store.dashboard().read_text();self.assertNotIn('<script>alert(1)</script>',s);self.assertIn('&lt;script&gt;',s)
 def test_forged_ocr_no_run(self):
  self.ingest();self.store.region('r1','fixture-surface-a',[0,0,800,110]);
  with self.assertRaisesRegex(Held,'run receipt required'):self.store.candidate('fake','r1','manufactured','engine-x','tesseract')
 def test_manual_historical_candidate_stays_held(self):
  self.m.update(scope='historical',genre='chronicle',source_url='https://example.invalid/source')
  for s in self.m['surfaces']:s['mapping_status']='pending'
  self.m['evidence'][0]['role']='catalogue';other=copy.deepcopy(self.m['evidence'][0]);other.update(id='rights-2',role='rights');self.m['evidence'].append(other);self.ev['rights-2']=self.ev['fixture-authority'];self.ingest();self.store.region('real-r','fixture-surface-a',[0,0,100,100]);sha=self.store.candidate('real-candidate','real-r','synthetic NEGATIVE TEST','test-author','human_transcription',layer='diplomatic_candidate')
  with self.assertRaisesRegex(Held,'real human approval not implemented'):self.store.review('bad','real-candidate',sha,'sim-reviewer-2','accept')
  with self.assertRaises(Held):self.store.export(self.root/'bad.json',['real-candidate'])
 def test_rights_denied_on_dashboard(self):
  self.ingest();self.store.restrict_right('fixture-asset','view');s=self.store.dashboard().read_text();self.assertNotIn('file://',s);self.assertIn('viewing held',s)
if __name__=='__main__':unittest.main()

import tempfile,unittest,copy
from pathlib import Path
from unittest.mock import patch
from mip.core import Held,Store,digest
from mip.fixtures import fixture_inputs
from mip.ocr_benchmark import model_manifest,verified_model_bytes,run_benchmark,parse_tsv,normalized,distance,MODELS
class ModelGateTests(unittest.TestCase):
    def test_manifest_exact_receipts(self):
        r=model_manifest();self.assertEqual(len(r),6)
        self.assertEqual(r['tessdata_fast','sin.traineddata']['sha256'],'bc75c6df2375a30c9f7e759fa7d4b58ae3ecf9ce72668a702d01acb13e551422')
    def test_missing_model_no_cpu(self):
        with tempfile.TemporaryDirectory() as td,patch('mip.ocr_benchmark.subprocess.run') as p:
            with self.assertRaisesRegex(Held,'missing local model'):run_benchmark(Path(td)/'out',td,td,td)
            p.assert_not_called()
    def test_wrong_license_no_cpu(self):
        with tempfile.TemporaryDirectory() as td,patch('mip.ocr_benchmark.subprocess.run') as p:
            root=Path(td);(root/MODELS[0]).mkdir();(root/MODELS[0]/'LICENSE').write_bytes(b'fake')
            with self.assertRaisesRegex(Held,'wrong model provenance hash: LICENSE'):run_benchmark(root/'out',root,root,root)
            p.assert_not_called()
    def mock_files(self,td):
        d=Path(td)/MODELS[0];d.mkdir();files={'LICENSE':b'Apache License Version 2.0','README.md':b'Apache-2.0','sin.traineddata':b'exact'}
        rows={(MODELS[0],k):{'bytes':len(v),'sha256':digest(v)} for k,v in files.items()}
        for k,v in files.items():(d/k).write_bytes(v)
        return d,rows
    def test_wrong_model_hash(self):
        with tempfile.TemporaryDirectory() as td:
            d,rows=self.mock_files(td)
            with patch('mip.ocr_benchmark.model_manifest',return_value=rows):
                self.assertEqual(verified_model_bytes(td,MODELS[0]),b'exact')
                (d/'sin.traineddata').write_bytes(b'wrong')
                with self.assertRaisesRegex(Held,'wrong model provenance hash: sin.traineddata'):verified_model_bytes(td,MODELS[0])
    def test_missing_model_after_valid_rights(self):
        with tempfile.TemporaryDirectory() as td:
            d,rows=self.mock_files(td);(d/'sin.traineddata').unlink()
            with patch('mip.ocr_benchmark.model_manifest',return_value=rows):
                with self.assertRaisesRegex(Held,'missing local model provenance file: sin.traineddata'):verified_model_bytes(td,MODELS[0])
    def test_historical_scope_never_executes(self):
        with patch('mip.ocr_benchmark.subprocess.run') as p:
            with self.assertRaisesRegex(Held,'historical OCR'):run_benchmark('/not-used','/not-used','/not-used','/not-used',scope='historical')
            p.assert_not_called()
    def test_store_historical_held_even_with_engine(self):
        with tempfile.TemporaryDirectory() as td,patch('mip.core.shutil.which',return_value='/fake/tesseract'),patch('mip.core.subprocess.run') as p:
            root=Path(td);m,img,ev=fixture_inputs(root/'input');m.update(scope='historical',genre='chronicle',source_url='https://example.invalid/source')
            for s in m['surfaces']:s['mapping_status']='pending'
            m['evidence'][0]['role']='catalogue';other=copy.deepcopy(m['evidence'][0]);other.update(id='rights-2',role='rights');m['evidence'].append(other);ev['rights-2']=ev['fixture-authority']
            store=Store(root/'ledger')
            try:
                store.import_image(m,img,ev);store.region('r1','fixture-surface-a',[0,0,100,100])
                self.assertEqual(store.ocr('r1','held','sin')['reason'],'historical_ocr_and_certification_held')
                self.assertEqual(len(store.all('reading')),0);p.assert_not_called();store.verify()
            finally:store.close()
    def test_unpinned_roman_or_sinhala_ledger_no_cpu(self):
        with tempfile.TemporaryDirectory() as td,patch('mip.core.shutil.which',return_value='/fake/tesseract'),patch('mip.core.subprocess.run') as p:
            root=Path(td);m,img,ev=fixture_inputs(root/'input');store=Store(root/'ledger')
            try:
                store.import_image(m,img,ev);store.region('r1','fixture-surface-a',[0,0,100,100])
                for lang in ('sin','eng'):
                    self.assertEqual(store.ocr('r1','held-'+lang,lang)['reason'],'official_model_provenance_required_use_synthetic_benchmark')
                self.assertEqual(len(store.all('reading')),0);p.assert_not_called();store.verify()
            finally:store.close()
    def test_tsv_instrumentation_fail_closed(self):
        with self.assertRaises(Held):parse_tsv('plain text',"Can't open tsv")
        raw='level\tpage_num\tconf\ttext\n5\t1\t99.25\tඅද\n'
        self.assertEqual(parse_tsv(raw,''),('අද',[99.25]))
    def test_distance_and_normalization(self):
        self.assertEqual(normalized('  අ  ද '),'අ ද');self.assertEqual(distance('abc','adc'),1)

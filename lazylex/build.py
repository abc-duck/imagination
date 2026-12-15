from pathlib import Path
import os, hashlib, urllib.request
os.chdir(Path(__file__).resolve().parent)
assets = [
    ('ec.tgz', 'https://registry.npmjs.org/ecdict/-/ecdict-0.0.4.tgz', '2ac11461f52d947aa3809e848533473c3ff538ac36bb97c12077179cae91e321'),
    ('lic.txt', 'https://raw.githubusercontent.com/skywind3000/ECDICT/master/LICENSE', 'f8552dd246f61a4e064569eae6194a01c6b3d63b03bf27c6ca863593c549ed0f'),
    ('apache.txt', 'https://www.apache.org/licenses/LICENSE-2.0.txt', 'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'),
    ('tesseract.min.js', 'https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js', 'a8e29918d098b2b06e1012bdaeffb4aec0445c5d5654709023e0bd1f442a80e8'),
    ('worker.min.js', 'https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/worker.min.js', 'aca1229639fc9907d86f96e825955a2b7c5716d17f3bc3acd71f9c7ab66181fc'),
    ('tesseract-core-lstm.wasm.js', 'https://cdn.jsdelivr.net/npm/tesseract.js-core@5.1.1/tesseract-core-lstm.wasm.js', '8f04aa0cc81e7bde33f80e92fa01a7a665f0b4884d098acf5de9c7104a11dfaa'),
    ('eng.traineddata.gz', 'https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int/eng.traineddata.gz', '45b4cb346724ac1774f1c36f42f182b887bcdb28ebe63e6fff90ac41f3fcff91'),
]
for name,url,digest in assets:
    path=Path(name)
    if not path.exists():
        print('Downloading', name)
        data=urllib.request.urlopen(url,timeout=180).read()
        if hashlib.sha256(data).hexdigest()!=digest:
            raise ValueError('Unexpected download: '+name)
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError('Unexpected file: '+name)
import tarfile,csv,json,base64,pathlib,re,io,html
P=pathlib.Path
t=tarfile.open('ec.tgz')
d={}
for r in csv.DictReader(io.TextIOWrapper(t.extractfile('package/assets/ecdict.csv'),encoding='utf-8-sig')):
 w=r['word']
 if not re.fullmatch("[a-z]+(?:[ '-][a-z]+){0,4}",w) or not r['translation']:continue
 rank=int(r['frq'] or 0) or int(r['bnc'] or 0)
 if ' ' in w:
  if not set(w.split()) & set('for on at with in to of into up by out off from over through after down about without away'.split()) or not r['definition']:continue
 elif not (r['tag'] or rank or r['collins'] or r['oxford']):continue
 tr=r['translation'].replace('\\n',' / ').split('[网络]')[0].strip(' /')
 if tr:d[w]=[r['phonetic'],tr[:85],r['definition'].split('\\n')[0][:85],rank,r['exchange']]
print(len(d),d.get('accomplish'))
def enc(f):return base64.b64encode(P(f).read_bytes()).decode()
s=P('ui.html').read_text('utf8').replace('DICTIONARY',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')).replace('LICENSES',html.escape(P('lic.txt').read_text('utf8')+t.extractfile('package/LICENSE').read().decode()+P('apache.txt').read_text('utf8')))
for a,b in [('WORKER','worker.min.js'),('CORE','tesseract-core-lstm.wasm.js'),('LANGDATA','eng.traineddata.gz')]:s=s.replace('@@'+a,enc(b))
P('index.html').write_text(s.replace('@@LIB',P('tesseract.min.js').read_text('utf8')),'utf8')


"""Print beds of the other print files at B and at the order station, read straight from the designer's Bambu Studio
project files (3mf/ in this folder, copies of the files on the designer's branches): every build item is placed with its
own transform, assigned to its plate from Metadata/model_settings.config, and moved into its plate (plates are laid out
by Bambu Studio in a grid, 1.2 bed widths apart). Drawn with the renderer of bed.py.
Writes bedx-<set>-<plate>.png and beds2.json. Run: python -I bed2.py [check]"""
import io, json, os, sys, zipfile, math
import xml.etree.ElementTree as ET
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from bed import render

NS = {'m': 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02', 'p': 'http://schemas.microsoft.com/3dmanufacturing/production/2015/06'}
PP = '{%s}path' % NS['p']
SETS = [('elec', 'GLACIER_ELECTRONICS_V3_PRINT_THIS.3mf'), ('sens', 'SENSOR_BRACKETS_PRINT_THIS_FIXED.3mf'), ('bos', 'BOS-1_rev4_PRINT_THIS.3mf')]
BED, STRIDE = 256.0, 256.0 * 1.2

def mat(t):
    v = [float(x) for x in t.split()]
    M = np.eye(4); M[:3, :3] = np.array(v[:9]).reshape(3, 3).T; M[:3, 3] = v[9:12]   # 3MF row-vector order
    return M

def read(fn):
    z = zipfile.ZipFile(os.path.join(D, '3mf', fn)); files = {}
    def model(path):
        if path not in files: files[path] = ET.fromstring(z.read(path.lstrip('/')))
        return files[path]
    def mesh(path, oid):
        for o in model(path).iter('{%s}object' % NS['m']):
            if o.get('id') == str(oid):
                m = o.find('m:mesh', NS)
                if m is not None:
                    V = np.array([[float(v.get(a)) for a in 'xyz'] for v in m.find('m:vertices', NS)])
                    T = np.array([[int(t.get(a)) for a in ('v1', 'v2', 'v3')] for t in m.find('m:triangles', NS)])
                    return [V[T]]
                out = []
                for c in o.find('m:components', NS):
                    M = mat(c.get('transform', '1 0 0 0 1 0 0 0 1 0 0 0'))
                    for tri in mesh(c.get(PP, path), c.get('objectid')):
                        out.append(tri @ M[:3, :3].T + M[:3, 3])
                return out
        raise KeyError(oid)
    root = model('/3D/3dmodel.model')
    cfg = ET.fromstring(z.read('Metadata/model_settings.config'))
    names = {o.get('id'): next((m.get('value') for m in o.findall('metadata') if m.get('key') == 'name'), '') for o in cfg.findall('object')}
    plates = []
    for pl in cfg.findall('plate'):
        md = {m.get('key'): m.get('value') for m in pl.findall('metadata')}
        ids = [next(m.get('value') for m in mi.findall('metadata') if m.get('key') == 'object_id') for mi in pl.findall('model_instance')]
        plates.append((int(md['plater_id']), md.get('plater_name', ''), ids))
    plates.sort(); cols = math.ceil(math.sqrt(len(plates)))
    items = {it.get('objectid'): mat(it.get('transform', '1 0 0 0 1 0 0 0 1 0 0 0')) for it in root.find('m:build', NS)}
    out = []
    for k, (pid, pname, ids) in enumerate(plates):
        off = np.array([(k % cols) * STRIDE, -(k // cols) * STRIDE, 0.0]); tris, parts = [], []
        for oid in ids:
            M = items[oid]; t = np.concatenate([w @ M[:3, :3].T + M[:3, 3] for w in mesh('/3D/3dmodel.model', oid)]) - off
            lo, hi = t.reshape(-1, 3).min(0), t.reshape(-1, 3).max(0)
            tris.append(t); parts.append(dict(name=names.get(oid, oid), lo=[round(float(x), 1) for x in lo], hi=[round(float(x), 1) for x in hi]))
        allp = np.concatenate(tris).reshape(-1, 3); lo, hi = allp.min(0), allp.max(0)
        ok = bool(lo[0] >= -0.5 and lo[1] >= -0.5 and hi[0] <= BED + 0.5 and hi[1] <= BED + 0.5 and abs(lo[2]) < 0.5)
        out.append(dict(plate=pid, name=pname, parts=parts, on_bed=ok, tris=tris))
    return out

if __name__ == '__main__':
    rep = {}
    for key, fn in SETS:
        P = read(fn); rep[key] = []
        for p in P:
            print(key, p['plate'], 'on bed' if p['on_bed'] else 'OFF BED', len(p['parts']), 'parts:', p['name'])
            for q in p['parts']: print('   ', q['name'], q['lo'], q['hi'])
            if 'check' not in sys.argv:
                cols = [np.tile(np.array([186, 188, 196]), (len(t), 1)) for t in p['tris']]
                render(p['tris'], cols, os.path.join(D, f'bedx-{key}-{p["plate"]}.png'))
            rep[key].append({k: v for k, v in p.items() if k != 'tris'})
    io.open(os.path.join(D, 'beds2.json'), 'w', encoding='utf-8').write(json.dumps(rep, indent=1))

"""Turn ArtifactData list files into one db.json for the dashboard test harness.

Usage:
  python -I snapshot.py OUT.json COLLECTION=FILE [COLLECTION=FILE ...] [--doc PATH=JSONFILE ...]

Each FILE is a db_list result saved with as_file (one JSON object per line: id, data, ...).
COLLECTION is the path as the page reads it, e.g. tasks, meta, members/<uid>/requests.
--doc PATH=JSONFILE adds one document from a plain JSON file (e.g. coordinator/heartbeat).
The output maps collection path -> {doc id: data}, plus "__docs" for single documents.
Keep the output out of the repository: it holds member rows (the repo is public).
"""
import json
import sys


def read_list(path):
    out = {}
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            i = line.find('{')
            if i < 0:
                continue
            try:
                o = json.loads(line[i:])
            except ValueError:
                continue
            if 'id' in o and 'data' in o:
                out[o['id']] = o['data']
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    out_path, rest = argv[0], argv[1:]
    db, docs, mode = {}, {}, 'coll'
    for a in rest:
        if a == '--doc':
            mode = 'doc'
            continue
        key, _, path = a.partition('=')
        if mode == 'doc':
            docs[key] = json.load(open(path, encoding='utf-8'))
        else:
            db[key] = read_list(path) if path else {}
        mode = 'coll'
    db['__docs'] = docs
    json.dump(db, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False)
    for k, v in sorted(db.items()):
        print(k, len(v))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

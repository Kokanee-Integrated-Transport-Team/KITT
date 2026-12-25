# The tag reader page. Same drawing code as the hut pages; the small map uses the track of the map page.
import io, json, os, re, runpy
D = os.path.dirname(os.path.abspath(__file__)); g = runpy.run_path(os.path.join(D, 'build_hut.py'))
src = io.open(os.path.join(D, '..', 'train-paths', 'index.html'), encoding='utf-8').read(); i = src.index('const P={')
P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i:src.index('};', i)]))
ROWS = [('Tag reader', 'Reads the number of the train that passes, and at which place.', 'Two trains mixed up, and the track kept free for the wrong one.', 'A person puts a train back somewhere else, or the computer restarts.', 'The track detector feels that a train is there, but not which one.'),
('Two at each place', 'Their order shows which way the train really moves.', 'A train that keeps running the wrong way, toward another one.', 'A locomotive is put on the wrong way round. So the first move is slow, on free track.', 'With one reader we know it only at the next place. That can be too late.'),
('A tag on every car', 'If the last car is missing at a reader, the track behind stays closed.', 'The next train sent into a lost car. A lift that moves without the beer car.', 'A coupling opens, or the beer car stops at the wrong spot.', 'A second check: the detector feels a car only through special wheels, planned for all.'),
('Own 5 V supply', 'With its own fuse. Feeds only the three readers of a hut.', 'A fault in a reader cable that stops the controller of the hut.', 'A screw or a hatch pinches the cable under the shelf.', 'If the readers fail, turnout and signals go on working.'),
('Cover', 'Keeps rails, wires and screws off the board. Not designed yet.', 'Track power in the controller of the hut.', 'A loose track wire or a screw touches the board under the track.', 'The reader is wired straight to the controller.')]
rows = ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>' for r in ROWS)
rows += '<tr><td>If it goes wrong</td><td colspan="4" style="font-weight:400">Planned: one missed tag does not stop the train. If it is the tag of the last car, the track behind stays closed until a later reader sees that car. After three misses in a row the train gets no new trip until a person has looked. A wrong tag stops the train. A tag reader alone never reports a track as empty.</td></tr>'
g['sheet']('rfid.html', g['R']('rfid_part.html').replace('/*ROWS*/', rows).replace('/*PATHS*/', json.dumps(P)), 'TAG READERS (RFID)', 'How the railway knows which train is passing: a reader under the track reads a sticker under the train.')

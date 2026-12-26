"""Signals, tag readers, train detectors: the loading lift kit plus circuit symbols (from the turnout pages) and signal heads. 1 unit = 1 px, page 960 x 686."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitbase import *
LB = '#ececfb'
CSS2 = '<style>.sg .c2{display:flex;gap:26px}.sg .c2>div{flex:1 1 0;min-width:0}.sg .mt{margin-top:7px}.sg td i{font-style:normal;color:#c8102e}.sg li{margin-bottom:3px}.sg .nx{color:#2f3034;font-weight:600}.sg td.n1{width:18px}.sg .gy{color:#6c6d6f;font-weight:400}.sg .as td,.sg .as th{padding:2px 8px 2px 0;line-height:1.16}.sg .as svg{margin:0}.sg .mx td,.sg .mx th{padding-right:10px}</style>'
class D(S):
    def wi(s, *q, c=BL, w=1.7, dash=''): s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in q), c, w, dash=dash)
    def n(s, x, y, k, c=INK): s.c(x, y, 9, c, '#fff', 1.4); s.t(x, y + 4.4, str(k), 12.5, '#fff', 600, 'middle', 0)
    def dot(s, x, y, c=BL): s.c(x, y, 2.6, c, c, 0)
    def ter(s, x, y, c=INK): s.c(x, y, 2.8, '#fff', c, 1.3)
    def box(s, x, y, w, h, lines, f=BG, st=GR, z=12.5, head=1, dy=14.5, rx=3):
        s.r(x, y, w, h, f, st, 1.3, rx); y0 = y + h/2 + 4.4 - (len(lines) - 1)*dy/2
        for i, l in enumerate(lines): s.t(x + w/2, y0 + i*dy, l, z, INK, 600 if i == 0 and head else 400, 'middle', 0)
    def no(s, x, y, on=0, c=INK, h=12):            # one contact on a horizontal wire, returns its ends
        s.l(x - h, y, x + h - (0 if on else 2), y - (0 if on else 10), c, 1.8); s.ter(x - h, y); s.ter(x + h, y); return x - h, x + h
    def co(s, x, y, up=1, c=INK, L=30, g=13):      # change-over: common left at (x, y), throws at (x+L, y-g) and (x+L, y+g)
        s.l(x, y, x + L, y - g if up else y + g, c, 1.9); s.ter(x, y); s.ter(x + L, y - g); s.ter(x + L, y + g)
    def res(s, x, y, v='', c=INK, w=26, up=1, vert=0):
        if vert: s.r(x - 5, y - w/2, 10, w, '#fff', c, 1.3)
        else: s.r(x - w/2, y - 5, w, 10, '#fff', c, 1.3)
        if v: s.t(x + (10 if vert else 0), y + (4 if vert else (-9 if up else 19)), v, 12, INK, 400, 'start' if vert else 'middle')
    def fuse(s, x, y, v='', c=INK, up=1): s.r(x - 11, y - 4, 22, 8, '#fff', c, 1.2); s.l(x - 11, y, x + 11, y, c, 1); v and s.t(x, y + (-8 if up else 17), v, 12, INK, 400, 'middle')
    def dio(s, x, y, c=INK): s.p(f'M{x-6} {y-6}L{x+6} {y}L{x-6} {y+6}zM{x+6} {y-6}V{y+6}', c, 1.3, '#fff')
    def led(s, x, y, c=INK, f='#fff'): s.p(f'M{x-6} {y-6}L{x+6} {y}L{x-6} {y+6}zM{x+6} {y-6}V{y+6}', c, 1.3, f); s.l(x - 1, y - 8, x + 4, y - 14, c, 1); s.l(x + 5, y - 8, x + 10, y - 14, c, 1)
    def gnd(s, x, y, c=INK, t='0 V'): s.p(f'M{x} {y}V{y+7}M{x-8} {y+7}H{x+8}M{x-4.5} {y+10.5}H{x+4.5}', c, 1.4); t and s.t(x + 12, y + 12, t, 12, GR)
    def coil(s, x, y, name, on=0, w=52, h=22): s.r(x - w/2, y - h/2, w, h, LB if on else '#fff', BL if on else INK, 1.5, 1); s.t(x, y + 4.4, name, 12.5, INK, 600, 'middle', 0)
    def tr(s, x, y, gate='', below=1, c=INK):      # transistor used as a switch to 0 V, on a horizontal wire
        s.r(x - 11, y - 9, 22, 18, '#fff', c, 1.3, 9); s.l(x - 5, y - 4, x - 5, y + 4, c, 1.6); s.l(x + 1, y - 4, x + 1, y + 4, c, 1.6)
        if gate: s.t(x, y + (24 if below else -14), gate, 12, BL, 600, 'middle')
def pair(a_foot): return a_foot + ' <span class="nx">Details on the next page.</span>'

# --- signal heads: green, yellow, red from the top; lit = the light that is on; fl = flashing
LAMP = {'g': '#19b85c', 'y': '#f0b400', 'r': '#e0182d'}
def head(s, x, y, lit='', fl=0, k=1.0):
    """one head, centre x, top y; returns its height"""
    h = 37*k; s.r(x - 8*k, y, 16*k, h, '#2b2c30', 'none', 0, 3*k)
    for j, c in enumerate('gyr'):
        cy = y + (7.5 + 11*j)*k; s.c(x, cy, 4.7*k, LAMP[c] if lit == c else '#5b5d62', 'none', 0)
        if lit == c and fl: s.p(''.join(f'M{x+q*11*k:.1f} {cy:.1f}h{q*6*k:.1f}M{x+q*10.4*k:.1f} {cy-4*k:.1f}l{q*4.6*k:.1f} {-3*k:.1f}M{x+q*10.4*k:.1f} {cy+4*k:.1f}l{q*4.6*k:.1f} {3*k:.1f}' for q in (1, -1)), '#8a6a00' if c == 'y' else RD, 1.4)
    return h
def mast(s, x, y, heads, fl=-1, plate=0, pole=12, k=1.0):
    """heads: list of lit letters from the top; y = top; returns the y of the foot"""
    for i, l in enumerate(heads): head(s, x, y + i*39*k, l, i == fl, k)
    b = y + len(heads)*39*k - 2*k
    if plate: s.r(x - 6*k, b + 2, 12*k, 12*k, '#fff', INK, 1); s.t(x, b + 2 + 10*k, 'A', 12, INK, 600, 'middle', 0); s.l(x, b + 2 + 12*k, x, b + 2 + 12*k + pole, GR, 2.4); b += 2 + 12*k
    else: s.l(x, b, x, b + pole, GR, 2.4)
    s.r(x - 7, b + pole, 14, 3, GR, 'none', 0); return b + pole + 3
def icon(heads, fl=-1, plate=0, w=46):
    s = S(w, len(heads)*39 + (16 if plate else 2)); 
    for i, l in enumerate(heads): head(s, w/2, 1 + i*39, l, i == fl)
    if plate: s.r(w/2 - 6.5, len(heads)*39 + 1, 13, 13, '#fff', INK, 1); s.t(w/2, len(heads)*39 + 12, 'A', 12, INK, 600, 'middle', 0)
    return s.html()
CSS2 = CSS2.replace('</style>', '.sg .nt{margin:4px 0 0;line-height:1.25}</style>')

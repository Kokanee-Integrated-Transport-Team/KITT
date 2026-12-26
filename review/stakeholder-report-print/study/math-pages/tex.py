"""tex.py: a small part of TeX notation -> MathML. m('x_i^2') -> <math>..</math>"""
import re, html
GR = dict(alpha='α', beta='β', gamma='γ', delta='δ', eps='ε', kappa='κ', lam='λ', mu='μ', pi='π', rho='ρ', sigma='σ', tau='τ', theta='θ', omega='ω', varrho='ϱ', phi='φ')
OP = {'le': '≤', 'ge': '≥', 'in': '∈', 'notin': '∉', 'cap': '∩', 'cup': '∪', 'bigcup': '⋃', 'empty': '∅', 'ne': '≠', 'sim': '~', 'pm': '±', 'times': '×', 'cdot': '·', 'to': '→', 'To': '⇒', 'gets': '←', 'forall': '∀', 'exists': '∃', 'nexists': '∄', 'sub': '⊆', 'and': '∧', 'or': '∨', 'int': '∫', 'lfloor': '⌊', 'rfloor': '⌋', 'mid': '|', 'set': '∖', 'dots': '…', 'approx': '≈', 'd': 'd'}
UN = {'min', 'max', 'argmin', 'argmax', 'sum', 'bigcup'}
FN = {'ln', 'exp', 'log', 'clip'}
def tok(s): return re.findall(r'\\[A-Za-z]+|\\[,;(){}\[\]| ]|[0-9]+(?:[.,][0-9]+)*|\s+|.', s)
class P:
    def __init__(s, t): s.t = [x for x in tok(t) if not x.isspace()]; s.raw = tok(t); s.i = 0
def conv(src):
    # \text{..} keeps its spaces: taken out first
    keep = []
    def k(m): keep.append(m[1]); return '\\txt%s ' % chr(65 + len(keep) - 1)
    src = re.sub(r'\\text\{([^}]*)\}', k, src); T = [x for x in tok(src) if not x.isspace()]; pos = [0]
    def peek(): return T[pos[0]] if pos[0] < len(T) else None
    def nxt(): x = T[pos[0]]; pos[0] += 1; return x
    def group(end):
        o = []
        while peek() is not None and peek() != end: o.append(script())
        if end: assert peek() == end, (src, end); nxt()
        return ''.join(o)
    def arg():
        if peek() == '{': nxt(); return '<mrow>' + group('}') + '</mrow>'
        return atom()[0]
    def atom():
        x = nxt()
        if x == '{': return '<mrow>' + group('}') + '</mrow>', 0
        if x[0] == '\\':
            n = x[1:]
            if n.startswith('txt'): return '<mtext>%s</mtext>' % html.escape(keep[ord(n[3]) - 65]).replace(' ', '\u00a0'), 0
            if n == 'frac': a = arg(); b = arg(); return f'<mfrac>{a}{b}</mfrac>', 0
            if n == 'sqrt': return f'<msqrt>{arg()}</msqrt>', 0
            if n in ('hat', 'bar'): return '<mover accent="true">%s<mo stretchy="false">%s</mo></mover>' % (arg(), '^' if n == 'hat' else '¯'), 0
            if n == 'rm': assert nxt() == '{'; o = ''; 
            if n == 'rm':
                while peek() != '}': o += nxt()
                nxt(); return f'<mi mathvariant="normal">{o}</mi>', 0
            if n == 'cal': assert nxt() == '{'; c = nxt(); nxt(); return '<mi>%s</mi>' % {'F': 'ℱ', 'Z': '𝒵', 'P': '𝒫', 'S': '𝒮', 'U': '𝒰'}[c], 0
            if n == 'one': return '<mn>𝟙</mn>', 0
            if n in UN: return ('<mo movablelimits="false">∑</mo>' if n == 'sum' else '<mo movablelimits="false">⋃</mo>' if n == 'bigcup' else f'<mo movablelimits="false" lspace="0.14em" rspace="0.12em">{"arg&#x2009;min" if n == "argmin" else n}</mo>'), 1
            if n in FN: return f'<mspace width="0.14em"/><mi mathvariant="normal">{n}</mi><mspace width="0.12em"/>', 0
            if n in GR: return f'<mi>{GR[n]}</mi>', 0
            if n == 'd': return '<mspace width="0.12em"/><mi mathvariant="normal">d</mi>', 0
            if n in ('empty', 'forall'): return '<mi mathvariant="normal">%s</mi>' % OP[n], 0
            if n in OP: return f'<mo stretchy="false">{OP[n]}</mo>', 0
            if n in ',;': return '<mspace width="%s"/>' % ('0.2em' if n == ',' else '0.8em'), 0
            if n in '([{': return '<mrow><mo fence="true" stretchy="true">%s</mo>%s</mrow>' % (n, fence()), 0
            if n == 'cases':
                assert nxt() == '{'; R = [[]]; cell = []
                while True:
                    y = peek()
                    if y == '}': nxt(); R[-1].append(''.join(cell)); break
                    if y == '&': nxt(); R[-1].append(''.join(cell)); cell = []; continue
                    if y == ';': nxt(); R[-1].append(''.join(cell)); cell = []; R.append([]); continue
                    cell.append(script())
                return '<mrow><mo fence="true" stretchy="true">{</mo><mtable columnalign="left left" rowspacing="0.15em" columnspacing="0.8em">' + ''.join('<mtr>' + ''.join(f'<mtd><mrow>{c}</mrow></mtd>' for c in r) + '</mtr>' for r in R) + '</mtable></mrow>', 0
            raise ValueError((n, src))
        if x[0].isdigit(): return f'<mn>{x}</mn>', 0
        if x.isalpha(): return f'<mi>{x}</mi>', 0
        if x == '-': x = '−'
        if x == "'": return '<mo>′</mo>', 0
        if x in '()[]{}|': return f'<mo stretchy="false">{x}</mo>', 0
        return f'<mo stretchy="false">{html.escape(x)}</mo>', 0
    def fence():
        o = []
        while peek() not in ('\\)', '\\]', '\\}'):
            assert peek() is not None, src
            o.append(script())
        c = nxt()[1]; return ''.join(o) + f'<mo fence="true" stretchy="true">{c}</mo>'
    def script():
        b, u = atom(); lo = hi = None
        while peek() in ('_', '^'):
            if nxt() == '_': lo = arg()
            else: hi = arg()
        if lo is None and hi is None: return b
        if u: return f'<munderover>{b}{lo}{hi}</munderover>' if lo and hi else f'<munder>{b}{lo}</munder>' if lo else f'<mover>{b}{hi}</mover>'
        return f'<msubsup>{b}{lo}{hi}</msubsup>' if lo and hi else f'<msub>{b}{lo}</msub>' if lo else f'<msup>{b}{hi}</msup>'
    return group(None)
def m(s, display=False): return '<math%s>%s</math>' % (' display="block" displaystyle="true"' if display else '', '<mrow>' + conv(s) + '</mrow>')

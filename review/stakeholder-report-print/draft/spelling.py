# python -I spelling.py <file or folder> ... : lists American spellings in the text a person reads (tags, styles and code names are left out)
import io,os,re,sys
W=r"""colors?|colored|coloring|colorful|gray(?:s|ed|ish)?|centers?|centered|centering|meters?(?<!meters)|millimeters?|centimeters?|kilometers?|liters?|fibers?|theaters?|labors?|neighbors?|neighboring|neighborhoods?|favorites?|favors?|favorable|behaviors?|honors?|harbors?|humor|odors?|rumors?|vapors?|armor|flavors?|defense|offense|catalogs?|cataloged|dialogs?|analogs?|checkbooks?|labeled|labeling|unlabeled|traveled|traveling|travelers?|canceled|canceling|modeled|modeling|signaled|signaling|fueled|fueling|leveled|leveling|totaled|channeled|tunneled|funneled|paneled|dialed|dialing|jeweled|beveled|swiveled|counseled|analyze|analyzed|analyzes|analyzing|paralyzed?|fulfill|skillful|willful|enrollment|installment|plows?|mold(?:s|ed|ing)?|molten|gages?|jewelry|pajamas|skeptical|maneuvers?|maneuvering|esthetic|pediatric|check(?=\s+(?:number|payment|book))|whilst|tyres?|kerbs?|aluminium|organis\w+|recognis\w+|energis\w+|realis\w+|minimis\w+|maximis\w+|initialis\w+|normalis\w+|synchronis\w+|summaris\w+|prioritis\w+|optimis(?:e|ed|es|ing)|licens(?:e|es)|practis\w+|zee|ton(?=\s+weight)|sulfur|mom|toward(?!s)|afterward(?!s)|gotten"""
R=re.compile(r'(?<![\w#.@/-])('+W+r')(?![\w=(-]|:\s*[#\w])',re.I)
def text(p):
    h=io.open(p,encoding='utf-8',errors='replace').read()
    if p.endswith(('.html','.svg')):
        h=re.sub(r'<(style|script)\b.*?</\1>',lambda m:'\n'*m[0].count('\n'),h,flags=re.S|re.I); h=re.sub(r'<[^>]+>',lambda m:' '+' '.join(re.findall(r'(?:alt|title|aria-label|placeholder)="([^"]*)"',m[0]))+'\n'*m[0].count('\n'),h)
    if p.endswith('.md'): h=re.sub(r'`[^`\n]*`|https?://\S+','',h)
    return h
n=0
for a in sys.argv[1:]:
    fs=[a] if os.path.isfile(a) else [os.path.join(d,f) for d,_,F in os.walk(a) for f in F if f.endswith(('.html','.md','.svg','.py','.txt'))]
    for p in fs:
        for i,l in enumerate(text(p).split('\n'),1):
            for m in R.finditer(l): n+=1; print(f'{os.path.relpath(p,a) if p!=a else os.path.basename(p)}:{i}: {m[1]} | {l[max(0,m.start()-45):m.end()+45].strip()}')
print(n,'found')

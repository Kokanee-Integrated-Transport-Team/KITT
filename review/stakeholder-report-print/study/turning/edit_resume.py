import io
W='C:/Users/Matthew/.claude/projects/C--Users-Matthew-Ron/db81e533-3cde-4117-b9b6-5de700bc9dbc/workflows/scripts/'
def ed(f,pairs):
    h=io.open(W+f,encoding='utf-8',newline='').read()
    for a,b in pairs:
        assert h.count(a)==1,(f,h.count(a),a); h=h.replace(a,b)
    io.open(W+f,'w',encoding='utf-8',newline='').write(h); print('ok',f)
ed('build-kitt-link-planned-panels-wf_0aa0db0f-82c.js',[
 ('git -C ${T} diff origin/main (new files included)','git -C ${T} diff origin/main...HEAD (three dots: main has moved on, pull request 127 with the System tab in place of the Wiring tab was merged after this branch was cut)'),
 ('Fix these review faults in ${T} (check each first;','First merge origin/main into the branch ron/kitt-link-panels (git fetch, git merge origin/main, never a rebase or force): main now has the System tab in place of the Wiring tab (pull request 127), so tab keys, tab counts, help and docs must be right again with both changes in. An earlier run of this step may have been stopped half way: look at git status and the log first and keep good work. Then fix these review faults in ${T} (check each first;')])
ed('cirkitt-planned-wire-numbers-wf_6e5f9d79-1d6.js',[
 ('Fix these faults in ${B} after checking each','An earlier run of this step was stopped half way and left uncommitted changes in ${B}: read git status and git diff first, keep what is good, finish it. Also merge origin/main into the branch (never a rebase or force; main now has the System tab, pull request 127). Fix these faults in ${B} after checking each')])

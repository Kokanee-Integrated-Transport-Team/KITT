"""nrun.py <set> [workers=6] [seconds=85]: writes the list of a set and runs it in Node -> n_<set>.jsonl"""
import sys,json,subprocess
sys.dont_write_bytecode=True
import lists
k=sys.argv[1]; json.dump(lists.jobs(k),open('node/l_%s.json'%k,'w'))
print(subprocess.run(['C:/Users/Matthew/Ron/tools/node/node.exe','node/run.mjs','node/l_%s.json'%k,'n_%s.jsonl'%k,sys.argv[2] if len(sys.argv)>2 else '6',sys.argv[3] if len(sys.argv)>3 else '60'],capture_output=True,text=True).stdout)

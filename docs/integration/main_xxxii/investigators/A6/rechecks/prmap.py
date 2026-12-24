import json,subprocess,sys
d=json.load(open('/mnt/project-files/bibliotheca/raw/prs.json'))
heads={}
for p in d: heads[p['sha']]=p['n']
def pr_for(commit):
    # find merge commit on main that contains commit: first-parent merges
    out=subprocess.run(['git','-C','/home/claude/succ','log','--merges','--ancestry-path','--format=%H %s',commit+'..58fc90ef'],capture_output=True,text=True).stdout.splitlines()
    for line in reversed(out):
        if 'Merge pull request #' in line:
            return int(line.split('#')[1].split()[0].rstrip(':'))
    return None
for c in sys.argv[1:]: print(c, pr_for(c))

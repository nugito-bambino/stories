import os,re,glob,collections,difflib,datetime,subprocess,statistics as st
ROOTS=["stories","snippets"]
def wc(p):
    try: return len(open(p,encoding="utf-8",errors="ignore").read().split())
    except: return 0
units=[]
for r in ROOTS:
    for idx in glob.glob(f"{r}/**/history/INDEX.md",recursive=True):
        if "companion_author" in idx: continue
        u=os.path.dirname(os.path.dirname(idx))
        if not os.path.isfile(f"{u}/current/edits.md"): continue
        units.append(u)
print("units with history:",len(units))
# origin + first date
who=collections.Counter(); origin={}; first={}
for u in units:
    lines=[l for l in open(f"{u}/history/INDEX.md") if l.startswith("- ")]
    d=[re.match(r"- (\d{4}-\d\d-\d\d)",l).group(1) for l in lines if re.match(r"- (\d{4}-\d\d-\d\d)",l)]
    first[u]=min(d) if d else None
    for l in lines:
        m=re.search(r" · (claude|nugito|voice|legacy) · ",l)
        if m: who[m.group(1)]+=1
    txt="".join(lines)
    v=("voice-raw" in txt) or glob.glob(f"{u}/history/*/*voice-raw*")
    g=re.search(r"p1-(bones|generate|rebuild)|quick-gen|intent-pass",txt)
    origin[u]="voice" if v else ("generated" if g else "other")
print("snapshots by who:",dict(who))
oc=collections.Counter(origin.values()); print("unit origin:",dict(oc))
# words by origin
wo=collections.Counter()
for u in units: wo[origin[u]]+=wc(f"{u}/current/edits.md")
print("current words by origin:",dict(wo))
# weekly origin
wk=collections.defaultdict(collections.Counter)
for u in units:
    if first[u]:
        dt=datetime.date.fromisoformat(first[u]); w=dt-datetime.timedelta(days=dt.weekday())
        wk[str(w)][origin[u]]+=1
for w in sorted(wk): print("week of",w,dict(wk[w]))
# transcript vs final for voice units
pairs=[]
for u in units:
    tr=glob.glob(f"{u}/history/*/*voice-raw*/transcript.md")
    if tr:
        t=sum(wc(x) for x in tr); f=wc(f"{u}/current/edits.md"); pairs.append((t,f,u))
tt=sum(p[0] for p in pairs); ff=sum(p[1] for p in pairs)
print(f"voice units with transcripts: {len(pairs)}; transcript words {tt}; final words {ff}; ratio final/transcript {ff/tt:.2f}")
# nugito markup: words added in nugito snapshots vs parent
added=0; removed=0; n=0
for u in units:
    for meta in glob.glob(f"{u}/history/*/*_nugito_*/meta.yaml"):
        d=os.path.dirname(meta); m=open(meta).read()
        par=re.search(r"^parent: (.+)$",m,re.M)
        cur=f"{d}/edits.md"
        if not os.path.isfile(cur): continue
        pre=f"{d}/edits-pre-nugito.md"
        if not os.path.isfile(pre) and par and par.group(1)!="none":
            pp=f"{u}/history/{par.group(1).strip()}"
            pre=f"{pp}/edits.md" if os.path.isfile(f"{pp}/edits.md") else (f"{pp}/draft.md" if os.path.isfile(f"{pp}/draft.md") else None)
        if not pre or not os.path.isfile(pre): continue
        a=open(pre,errors="ignore").read().split(); b=open(cur,errors="ignore").read().split()
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if op in("insert","replace"): added+=j2-j1
            if op in("delete","replace"): removed+=i2-i1
        n+=1
print(f"nugito markup snapshots diffed: {n}; words typed in (inserted/replaced): {added}; words removed: {removed}")
# total words now
cur=sum(wc(f"{u}/current/edits.md") for u in units)
print("current edits.md words (units w/ history):",cur)
allmd=sum(wc(p) for p in glob.glob("**/*.md",recursive=True) if not p.startswith((".git","unsorted")))
hist=sum(wc(p) for p in glob.glob("**/history/**/*.md",recursive=True))
zet=sum(wc(p) for p in glob.glob("**/zettelkasten/**/*.md",recursive=True)+glob.glob("shared-zettelkasten/**/*.md",recursive=True))
sk=sum(wc(p) for p in glob.glob("skills/**/*.md",recursive=True)+glob.glob("docs/**/*.md",recursive=True))
print(f"all markdown words in repo: {allmd}; of which history snapshots: {hist}; zettels: {zet}; skills+docs: {sk}")
# git
log=subprocess.run(["git","log","--format=%H%x00%ad%x00%B%x1e","--date=short"],capture_output=True,text=True).stdout.split("\x1e")
co=sum(1 for c in log if "Co-Authored-By: Claude" in c); tot=sum(1 for c in log if c.strip())
print(f"commits: {tot}; with a Claude co-author trailer: {co}")
ds=sorted(c.split("\x00")[1] for c in log if c.strip())
print("first commit",ds[0],"; first unit snapshot",min(x for x in first.values() if x))
since=[d for d in ds if d>="2026-10-01"]; print("commits since 2026-10-01:",len(since))

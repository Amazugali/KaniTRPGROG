#!/usr/bin/env python3
"""Read-only HTML inventory and inbound-link audit. Python 3.10+."""
import csv, re, json, posixpath, unicodedata, argparse
from pathlib import Path
from collections import defaultdict
from html.parser import HTMLParser
from urllib.parse import urlsplit, urljoin, unquote, quote
HOST="amazugali.github.io"
PREFIX="/KaniTRPGROG/"
def norm(s): return unicodedata.normalize("NFC",s).casefold()
class Parser(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs=[]; self.base=None; self.title=""; self.in_title=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="base" and self.base is None: self.base=a.get("href")
        if tag=="title": self.in_title=True
        if tag in ("a","area","frame","iframe"):
            v=a.get("href") or a.get("src")
            if v: self.refs.append((v,self.getpos()[0],tag))
    def handle_endtag(self,tag):
        if tag=="title": self.in_title=False
    def handle_data(self,data):
        if self.in_title: self.title+=data
    handle_startendtag=handle_starttag
def resolve(source,raw,base,files):
    raw=raw.strip().replace("\\","/")
    if not raw or raw.startswith("#"): return None
    origin="https://"+HOST+PREFIX+quote(source,safe="/")
    try: u=urlsplit(urljoin(urljoin(origin,base) if base else origin,raw))
    except ValueError: return None
    if u.scheme not in ("http","https") or u.hostname!=HOST: return None
    if not u.path.startswith(PREFIX): return None
    p=posixpath.normpath(unquote(u.path[len(PREFIX):]))
    if u.path.endswith("/") or p+"/index.html" in files: p=posixpath.join(p,"index.html")
    return p if p.lower().endswith((".html",".htm")) else None
def group(p):
    a=p.split("/")
    if a[0]=="CoC" and len(a)>2: return "/".join(a[:2])
    if a[0]=="YGGDRASIL" and len(a)>3: return "/".join(a[:3])
    if a[0] in ("CoC","YGGDRASIL"): return "/".join(a[:-1])
    return ""
def main():
    ap=argparse.ArgumentParser();ap.add_argument("root",nargs="?",default=".");ap.add_argument("--out",default="full_link_audit");args=ap.parse_args()
    root=Path(args.root).resolve();out=Path(args.out).resolve()
    if not all((root/x).is_dir() for x in ("CoC","YGGDRASIL")): raise SystemExit("Run inside KaniTRPGROG")
    files={}
    for p in root.rglob("*"):
        a=p.relative_to(root).parts
        if any(x in (".git","__MACOSX","link_repair_backup","full_link_audit","__pycache__") or x.startswith("._") for x in a): continue
        if p.is_file() and p.suffix.lower() in (".html",".htm"): files["/".join(a)]=p
    folded=defaultdict(list);names=defaultdict(list);groups=defaultdict(list)
    for p in files:
        folded[norm(p)].append(p);names[norm(posixpath.basename(p))].append(p)
        if group(p): groups[group(p)].append(p)
    inbound=defaultdict(set); edges=defaultdict(set); broken={}; errors=[]; titles={}; plain=[]; refs_count=0
    for source,path in sorted(files.items()):
        try:
            b=path.read_bytes()
            for enc in ("utf-8-sig","cp932","euc_jp","iso2022_jp"):
                try: content=b.decode(enc);break
                except UnicodeError: pass
            else: raise UnicodeError("unknown encoding")
            parser=Parser();parser.feed(content);parser.close();titles[source]=parser.title.strip()
        except Exception as e: errors.append((source,str(e)));continue
        refs=parser.refs
        for m in re.finditer(r'"link"\s*:\s*("(?:[^"\\]|\\.)*")',content):
            try:
                v=json.loads(m.group(1))
                if isinstance(v,str): refs.append((v,content.count("\n",0,m.start())+1,"json"))
            except ValueError: pass
        for raw,line,kind in refs:
            dest=resolve(source,raw,parser.base,files)
            if dest is None: continue
            refs_count+=1
            if dest in files:
                if dest!=source: inbound[dest].add(source);edges[source].add(dest)
                continue
            key=(source,raw,dest)
            if key in broken: broken[key][-1]+=1;continue
            candidates=folded.get(norm(dest),[]);reason="case_or_unicode"
            if not candidates:
                candidates=names.get(norm(posixpath.basename(dest)),[]);reason="same_filename"
            if not candidates or len(candidates)>1:
                same=groups.get(group(dest),[]) if group(dest) else []
                if same: candidates=same;reason="same_scenario_review"
            if not candidates: reason="unknown"
            broken[key]=[source,line,raw,dest,reason,len(candidates)," | ".join(sorted(candidates)),1]
    roots=[p for p in files if p in ("index.html","index.htm","freshmeeting/index.html","RIPfreshmeeting/index.html")]
    reachable=set(roots);todo=list(roots)
    while todo:
        for dest in edges[todo.pop()]:
            if dest not in reachable: reachable.add(dest);todo.append(dest)
    def write(name,header,rows):
        with (out/name).open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.writer(f);w.writerow(header);w.writerows(rows)
    out.mkdir(parents=True,exist_ok=True)
    write("broken_links.csv",["source","line","url","expected","reason","candidate_count","candidates","count"],broken.values())
    inventory=[];summary=[]
    for g,paths in sorted(groups.items()):
        linked=external=live=0
        for p in sorted(paths):
            sources=inbound[p]; outside={x for x in sources if group(x)!=g}
            linked+=bool(sources);external+=bool(outside);live+=p in reachable
            inventory.append([g,p,titles.get(p,""),len(sources),len(outside),p in reachable," | ".join(sorted(sources))])
        summary.append([g,len(paths),linked,external,live,len(paths)-external,len(paths)-live])
    header=["scenario","path","title","incoming","outside_scenario","reachable_from_index","sources"]
    write("log_inventory.csv",header,inventory)
    write("review_missing_links.csv",header,[r for r in inventory if not r[4] or not r[5]])
    write("scenario_summary.csv",["scenario","html_count","has_incoming","has_outside_incoming","reachable","no_outside_incoming","not_reachable"],summary)
    write("read_errors.csv",["path","error"],errors)
    msg=f"HTML files: {len(files)}\nReferences: {refs_count}\nBroken distinct: {len(broken)}\nLog HTML candidates: {len(inventory)}\nReview candidates: {sum(not r[4] or not r[5] for r in inventory)}\nRead errors: {len(errors)}\nEntry points: {', '.join(roots)}\nNo HTML modified."
    (out/"summary.txt").write_text(msg,encoding="utf-8-sig");print(msg)
if __name__=="__main__": main()

"""Read-only exact lookup of an explicitly indexed project or public issue.

No network access, automatic posting, command execution or fuzzy recommendations.
"""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent
REPO=r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
KEY=re.compile(r"("+REPO+r")(?:#([1-9][0-9]{0,9}))?")
URL=re.compile(r"https://github\.com/("+REPO+r")(?:/issues/([1-9][0-9]{0,9}))?/?")

def normalize(value):
    if not isinstance(value,str) or len(value)>512:raise ValueError("bounded exact repository or issue required")
    m=KEY.fullmatch(value) or URL.fullmatch(value)
    if not m or any(part in (".","..") for part in m[1].split("/")):raise ValueError("expected exact GitHub repository or issue")
    return (m[1]+("#"+m[2] if m[2] else "")).casefold()

def load_manifest(path):
    with Path(path).open("rb") as f:raw=f.read(256*1024+1)
    if len(raw)>256*1024:raise ValueError("index budget")
    def unique(pairs):
        result={}
        for k,v in pairs:
            if k in result:raise ValueError("duplicate index key")
            result[k]=v
        return result
    return json.loads(raw.decode("utf8"),object_pairs_hook=unique)

def lookup(value,manifest):
    if manifest.get("automated_posting") is not False:raise ValueError("read-only index policy not confirmed")
    entries={}
    for group in ("project_notes","research_cases"):
        for name,item in manifest[group].items():
            key=normalize(name)
            if key in entries or item.get("mode")!="read_only":raise ValueError("ambiguous or non-read-only entry")
            entries[key]=(name,item)
    key=normalize(value)
    if key not in entries:return {"found":False,"mode":"read_only","posting_authorized":False}
    name,row=entries[key]
    fields={k:row[k] for k in ("note_url","source_url","topic","question","unknown") if k in row}
    return {"found":True,"key":name,"mode":"read_only","posting_authorized":False,**fields}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("target")
    a=p.parse_args(argv)
    try:
        manifest=load_manifest(ROOT/"guestbook.json")
        result=lookup(a.target,manifest)
    except (OSError,ValueError,TypeError,KeyError,AttributeError,RecursionError):p.exit(2,"invalid or unsupported index lookup\n")
    print(json.dumps(result,ensure_ascii=True,sort_keys=True))
    return 0 if result["found"] else 1

if __name__=="__main__":raise SystemExit(main())

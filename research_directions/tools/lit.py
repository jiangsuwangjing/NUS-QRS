#!/usr/bin/env python3
"""Literature search/verify helper. Usage:
  lit.py arxiv "<arxiv query e.g. all:\"limit order book\" AND all:conformal>" [max=15] [sort=relevance|submittedDate]
  lit.py openalex "<free text>" [from_date=2023-01-01] [n=15]
  lit.py s2 "<free text>" [n=15]                 (Semantic Scholar; retries on 429)
  lit.py cites <OpenAlex W-id or DOI or arXiv id> [n=25]   (forward citations, newest first)
  lit.py refs <OpenAlex W-id or DOI or arXiv id>           (backward references)
  lit.py text <arXiv id> [regex]                 (full text of arXiv html/abs; with regex, prints context around matches e.g. "limitation|future work")
  lit.py verify <arXiv id | DOI> ...             (prints title/authors/year/venue from arXiv or Crossref)
"""
import sys, json, time, urllib.parse, urllib.request, re, xml.etree.ElementTree as ET
UA = {"User-Agent": "lit-review-helper/0.1"}
def get(url, tries=6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i < tries - 1:
                time.sleep(3 * (2 ** i)); continue
            return f"HTTPERROR {e.code}"
        except Exception as e:
            if i < tries - 1: time.sleep(3); continue
            return f"ERROR {e}"
NS = {"a": "http://www.w3.org/2005/Atom", "ax": "http://arxiv.org/schemas/atom"}
def arxiv(q, n=15, sort="relevance"):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": n, "sortBy": sort, "sortOrder": "descending"})
    x = get(url); time.sleep(3)
    try: root = ET.fromstring(x)
    except Exception: print(x[:300]); return
    print("total:", root.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults"))
    for e in root.findall("a:entry", NS):
        aid = e.findtext("a:id", namespaces=NS).split("/abs/")[-1]
        t = " ".join(e.findtext("a:title", namespaces=NS).split())
        au = [a.findtext("a:name", namespaces=NS) for a in e.findall("a:author", NS)]
        print(f"- arXiv:{aid} | {e.findtext('a:published', namespaces=NS)[:10]} | {t} | {', '.join(au[:3])}{' et al.' if len(au)>3 else ''}")
def oa_id(x):
    if x.startswith("W"): return x
    if re.match(r"^\d{4}\.\d{4,5}", x): x = "10.48550/arxiv." + re.sub(r"v\d+$", "", x)
    d = json.loads(get("https://api.openalex.org/works/doi:" + x + "?select=id"))
    return d["id"].split("/")[-1]
def oa_print(d):
    for w in d.get("results", []):
        loc = (w.get("primary_location") or {}).get("source") or {}
        print(f"- {w['id'].split('/')[-1]} | {w.get('publication_date')} | {w.get('title')} | {loc.get('display_name','')} | doi:{(w.get('doi') or '').replace('https://doi.org/','')} | cites:{w.get('cited_by_count')}")
SEL = "id,title,publication_date,doi,primary_location,cited_by_count"
def openalex(q, frm="2023-01-01", n=15):
    d = json.loads(get(f"https://api.openalex.org/works?search={urllib.parse.quote(q)}&filter=from_publication_date:{frm}&per_page={n}&select={SEL}"))
    print("total:", d.get("meta", {}).get("count")); oa_print(d)
def cites(x, n=25):
    w = oa_id(x); d = json.loads(get(f"https://api.openalex.org/works?filter=cites:{w}&per_page={n}&sort=publication_date:desc&select={SEL}"))
    print(f"cited by (total {d.get('meta',{}).get('count')}):"); oa_print(d)
def refs(x):
    w = oa_id(x); d = json.loads(get(f"https://api.openalex.org/works/{w}?select=title,referenced_works"))
    ids = [r.split("/")[-1] for r in d.get("referenced_works", [])]
    print("refs of:", d.get("title"), len(ids))
    for i in range(0, len(ids), 40):
        dd = json.loads(get(f"https://api.openalex.org/works?filter=openalex:{'|'.join(ids[i:i+40])}&per_page=50&select={SEL}")); oa_print(dd)
def s2(q, n=15):
    d = get("https://api.semanticscholar.org/graph/v1/paper/search?" + urllib.parse.urlencode({"query": q, "limit": n, "fields": "title,year,venue,externalIds,citationCount"}), tries=7)
    if d.startswith("HTTP") or d.startswith("ERROR"): print(d); return
    d = json.loads(d); print("total:", d.get("total"))
    for p in d.get("data", []):
        e = p.get("externalIds") or {}
        print(f"- {p.get('year')} | {p.get('title')} | {p.get('venue')} | arXiv:{e.get('ArXiv','')} doi:{e.get('DOI','')} | cites:{p.get('citationCount')}")
def verify(ids):
    for x in ids:
        if re.match(r"^\d{4}\.\d{4,5}(v\d+)?$", x):
            r = get("https://export.arxiv.org/api/query?id_list=" + x); time.sleep(3)
            try:
                e = ET.fromstring(r).find("a:entry", NS)
                t = " ".join(e.findtext("a:title", namespaces=NS).split())
                au = [a.findtext("a:name", namespaces=NS) for a in e.findall("a:author", NS)]
                print(f"OK arXiv:{x} | {e.findtext('a:published', namespaces=NS)[:10]} | {t} | {', '.join(au)} | comment: {(e.findtext('ax:comment', namespaces=NS) or '').strip()[:120]} | journal_ref: {e.findtext('ax:journal_ref', namespaces=NS) or ''}")
            except Exception: print(f"FAIL arXiv:{x}")
        else:
            r = get("https://api.crossref.org/works/" + urllib.parse.quote(x))
            try:
                m = json.loads(r)["message"]
                au = [f"{a.get('given','')} {a.get('family','')}".strip() for a in m.get("author", [])]
                yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
                print(f"OK doi:{x} | {yr} | {(m.get('title') or [''])[0]} | {', '.join(au)} | {(m.get('container-title') or [''])[0]}")
            except Exception:
                d = get("https://api.openalex.org/works/doi:" + x + "?select=title,publication_date,authorships")
                try:
                    d = json.loads(d); print(f"OK(openalex) doi:{x} | {d['publication_date']} | {d['title']} | {', '.join(a['author']['display_name'] for a in d['authorships'])}")
                except Exception: print(f"FAIL doi:{x}")
def text(aid, grep=None):
    import html as H
    r = get("https://arxiv.org/html/" + aid)
    if r.startswith("HTTP") or len(r) < 2000: r = get("https://arxiv.org/abs/" + aid)
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", r, flags=re.S)
    t = H.unescape(re.sub(r"<[^>]+>", " ", t)); t = re.sub(r"[ \t]+", " ", t); t = re.sub(r"\n\s*\n+", "\n", t)
    if grep:
        for m in re.finditer(grep, t, flags=re.I):
            print("...", t[max(0, m.start()-400): m.end()+600].replace("\n", " "), "...\n")
    else: print(t[:6000])
if __name__ == "__main__":
    if len(sys.argv) < 3: print(__doc__); sys.exit(0)
    c, a = sys.argv[1], sys.argv[2:]
    kw = dict(s.split("=", 1) for s in a[1:] if "=" in s)
    if c == "arxiv": arxiv(a[0], int(kw.get("max", 15)), kw.get("sort", "relevance"))
    elif c == "openalex": openalex(a[0], kw.get("from_date", "2023-01-01"), int(kw.get("n", 15)))
    elif c == "s2": s2(a[0], int(kw.get("n", 15)))
    elif c == "cites": cites(a[0], int(kw.get("n", 25)))
    elif c == "refs": refs(a[0])
    elif c == "verify": verify(a)
    elif c == "text": text(a[0], a[1] if len(a) > 1 else None)
    else: print(__doc__)

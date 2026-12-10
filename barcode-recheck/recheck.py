#!/usr/bin/env python3
"""Re-scan missing-image products by barcode. Run on your own computer (headed browser).
  pip install playwright openpyxl && playwright install chromium
  python recheck.py betterplace.xlsx out.xlsx [--all] [--limit N]
Default scope: rows with status 'חסר' whose EAN starts with 729 and differs from the HYP code.
Per row: search Google for the barcode, open top results, keep a page only if the barcode
appears in its HTML (text / JSON-LD gtin / meta). Extract title + og:image, then score name
overlap and supplier mention. If Google shows a captcha, solve it in the window; the script waits."""
import sys, re, time, json
import openpyxl
from urllib.parse import quote, urlparse
from playwright.sync_api import sync_playwright

SKIP = ('google.', 'youtube.', 'facebook.', 'instagram.', 'pinterest.', 'wikipedia.', 'gstatic.')
tok = lambda s: {w for w in re.findall(r'[\w֐-׿]{2,}', (s or '').lower())}

def google_links(pg, q):
    pg.goto('https://www.google.com/search?hl=iw&num=10&q=' + quote(q), wait_until='domcontentloaded')
    for _ in range(60):  # wait up to ~2min for manual captcha
        if 'sorry' not in pg.url and pg.query_selector('#search, #rso'): break
        time.sleep(2)
    out = []
    for a in pg.query_selector_all('#search a[href^="http"], #rso a[href^="http"]'):
        h = a.get_attribute('href')
        if h and not any(s in urlparse(h).netloc for s in SKIP) and h not in out: out.append(h)
    return out[:8]

def inspect(pg, url, ean):
    try:
        pg.goto(url, wait_until='domcontentloaded', timeout=30000); pg.wait_for_timeout(2500)
        html = pg.content()
    except Exception: return None
    if ean not in html and ean.lstrip('0') not in html: return None
    g = lambda sel, attr='content': (pg.query_selector(sel).get_attribute(attr) if pg.query_selector(sel) else None)
    img = g('meta[property="og:image"]') or g('meta[name="twitter:image"]')
    return dict(url=pg.url, title=pg.title(), image=img)

def main():
    src, dst = sys.argv[1], sys.argv[2]
    allrows, limit = '--all' in sys.argv, int(sys.argv[sys.argv.index('--limit')+1]) if '--limit' in sys.argv else None
    ws = openpyxl.load_workbook(src)['כל המוצרים']
    rows = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[6] in ('חסר', 'חסר (אין אתר)')
            and (allrows or (str(r[1]).startswith('729') and str(r[1]) != str(r[2])))]
    if limit: rows = rows[:limit]
    wb = openpyxl.Workbook(); o = wb.active
    o.append(['מס׳','ברקוד','HYP','שם מוצר','ספק','סטטוס חדש','כתובת תמונה','דף מקור','כותרת בדף','התאמת שם %','ספק מוזכר','הערה'])
    with sync_playwright() as p:
        b = p.chromium.launch(headless=False); pg = b.new_context(locale='he-IL').new_page()
        for r in rows:
            n, ean, hyp, name, sup = r[0], str(r[1]), str(r[2]), r[3], r[4]
            hit = None
            for q in (ean, f'{ean} {name}'):
                for u in google_links(pg, q):
                    hit = inspect(pg, u, ean)
                    if hit: break
                if hit: break
            if hit:
                sc = len(tok(name) & tok(hit['title'])) / max(1, len(tok(name)))
                supm = any(t in (hit['title'] or '').lower() for t in tok(sup) if len(t) > 2)
                st = 'נמצאה תמונה (ברקוד + שם)' if sc >= .5 else 'נמצאה לפי ברקוד – לבדיקת שם'
                o.append([n,ean,hyp,name,sup,st,hit['image'],hit['url'],hit['title'],round(sc*100),'כן' if supm else 'לא',''])
            else:
                o.append([n,ean,hyp,name,sup,'עדיין חסר',None,None,None,None,None,'ברקוד לא נמצא באף תוצאה'])
            wb.save(dst); print(n, ean, o.max_row and o.cell(o.max_row, 6).value, flush=True)
        b.close()
main()

"""Run at the KaniTRPGROG root. Read-only scan, reports in the home directory."""
from pathlib import Path
from datetime import datetime
from collections import Counter
from html import unescape
from urllib.parse import urlsplit
import csv,re,json
ROOT=Path('RIPfreshmeeting')
TAG=re.compile(r"""<(?![!?/])([a-z][\w:-]*)\b[^<>]*?\s(href|src|action|background|poster|data-src)\s*=\s*(?:"([^"]+)"|'([^']+)'|([^\s>]+))[^<>]*>""",re.I)
def load(p):
    data=p.read_bytes()
    for enc in ['utf-8-sig','cp932','euc_jp']:
        try:return data.decode(enc)
        except UnicodeError:pass
    raise ValueError('文字コード不明')
def scan(p,s):
    low=s.lower()
    if 'freshmeeting.com' not in low:return
    h=re.search('<h1[^>]*>(.*?)</h1>',s,re.S|re.I)
    title=unescape(re.sub('<[^>]+>','',h[1])).strip() if h else p.stem
    blocks=[m.span() for m in re.finditer(r'<!--\s*replay-links:begin\s*-->.*?<!--\s*replay-links:end\s*-->|<div class="replay-links-panel".*?</div>',s,re.S|re.I)]
    start=low.find('<main')
    last=0;line=1
    for m in TAG.finditer(s):
        url=unescape(next(v for v in m.groups()[2:] if v)).strip()
        if 'freshmeeting.com' not in url.lower():continue
        try:u=urlsplit(url);host=(u.hostname or '').lower().rstrip('.')
        except ValueError:continue
        if host!='freshmeeting.com' and not host.endswith('.freshmeeting.com'):continue
        line+=s.count('\n',last,m.start());last=m.start()
        panel=any(a<=last<b for a,b in blocks)
        region='セッションログ欄' if panel else '冒頭・説明' if start>=0 and last<start else '本文・その他'
        endpoint=u.path.split('/')[-1].lower()
        kind='旧操作ボタン' if endpoint in ['forumminutefile.php','forumopen.php','forumdel.php'] else '画像等' if m[2].lower() in ['src','background','poster','data-src'] or endpoint=='forumshowimage.php' else '旧添付' if endpoint=='forumfile.php' else 'その他'
        label=''
        if m[1].lower()=='a':
            label=' '.join(unescape(re.sub(r'<[^>]*>','',s[m.end():m.end()+800].split('</a>')[0])).split())[:180]
        yield [region,kind,title,p.as_posix(),line,m[2],label,url]
def safe(v):
    return "'"+v if isinstance(v,str) and v.startswith(('=', '+','-','@','\t','\r')) else v
def main():
    if not (ROOT/'index.html').is_file():raise SystemExit('KaniTRPGROG 直下に置いて実行してください')
    out=Path.home()/datetime.now().strftime('FreshMeeting_check_%Y%m%d_%H%M%S_%f')
    out.mkdir()
    names=['掲載場所','種類','ページ名','ファイル','行','属性','リンク表示','旧URL']
    counts=Counter();errors=[];n=0
    with (out/'old_urls.csv').open('x',encoding='utf-8-sig',newline='') as f,(out/'priority.csv').open('x',encoding='utf-8-sig',newline='') as g:
        allrows,priority=csv.writer(f),csv.writer(g)
        for w in [allrows,priority]:w.writerow(names)
        for folder in [ROOT,Path('freshmeeting'),Path('YGGDRASIL'),Path('CoC')]:
            for p in sorted(folder.rglob('*')):
                if p.suffix.lower() not in ('.htm','.html') or not p.is_file():continue
                try:
                    for r in scan(p,load(p)):
                        data=list(map(safe,r))
                        allrows.writerow(data)
                        counts[folder.name,r[0],r[1]]+=1
                        if folder==ROOT and (r[0]=='セッションログ欄' or (r[0]=='冒頭・説明' and r[1] in ('旧添付','その他'))):priority.writerow(data)
                    n+=1
                except (OSError,ValueError) as e:errors.append(str(p)+' '+str(e))
    result=[f'HTML読込 {n} / 旧参照 {sum(counts.values())} / 読込エラー {len(errors)}']+['  '.join(k)+'  '+str(v) for k,v in sorted(counts.items())]+errors
    (out/'summary.txt').write_text('\n'.join(result),encoding='utf-8-sig')
    print(*result,sep='\n');print('結果',out)
if __name__=='__main__':main()

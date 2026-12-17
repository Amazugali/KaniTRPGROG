"""Run at KaniTRPGROG root. Use --apply to save."""
import argparse
import json
import os
import re
import tempfile
from datetime import datetime
from pathlib import Path
from urllib.parse import quote, unquote

import html
ROOT = Path('RIPfreshmeeting')
CATALOG = ROOT / 'index.html'
SYSTEM='鋼鉄のユグドラシル'
KIND='小説'
TITLE='落語【壺算】'
BOOK=Path('YGGDRASIL/novel/Pot_Calculation/novel.html')
ROOMS={'novel-tsubozan':[TITLE,'年代不明','']}
def render_room(*args):
    raw=BOOK.read_bytes()
    for enc in ('utf-8-sig','cp932'):
        try:src=raw.decode(enc)
        except UnicodeDecodeError:continue
        if TITLE in src:break
    else:raise ValueError('原版のタイトルまたは文字コードを確認してください')
    rows=re.findall(r'<tr\b.*?</tr>',src,re.S)
    if not rows or len(rows)!=src.count('class="maintext"'):raise ValueError('本文の形式を確認してください')
    parts=[]
    for r in rows:
        imgs=re.findall(r'src="(img/[\w.-]+)"',r)
        pic=next((BOOK.parent/f for f in imgs if (BOOK.parent/f).is_file()),None)
        if not pic:raise ValueError('画像を確認してください '+str(imgs))
        url='../../'+quote(pic.as_posix())
        if pic.name=='pot.jpg':
            parts.append(f'<figure><img loading="lazy" src="{url}" alt="壺の挿絵"></figure>')
            continue
        who=re.search(r'class="name"[^>]*>(.*?)</div>',r,re.S)
        line=re.search(r'class="maintext"[^>]*>(.*?)</div>',r,re.S)
        if not who or not line:raise ValueError('本文を確認してください')
        name=html.escape(html.unescape(who[1]))
        body=''.join(x if re.fullmatch(r'</?(?:ruby|rt)>|<br\s*/?>',x) else html.escape(html.unescape(x)) for x in re.split(r'(</?(?:ruby|rt)>|<br\s*/?>)',line[1]))
        color={'守銭奴（YDF）':'#245e41','守銭奴（よろづや）':'#894b1a'}.get(name,'#49534a')
        parts.append(f'<div class="line"><img loading="lazy" src="{url}" alt=""><div><b style="color:{color}">{name}</b><p>{body}</p></div></div>')
    story='\n'.join(parts)
    return f"""<!doctype html>
<html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}｜{SYSTEM}</title>
<style>
*{{box-sizing:border-box}}html{{background:#f4f3ec;color:#232e28;border-top:5px solid #78bd45}}
body{{max-width:790px;margin:auto;padding:0 14px 42px;font:16px/1.8 system-ui,Meiryo,sans-serif}}
nav,footer{{display:flex;justify-content:space-between;padding:16px 2px;font-size:14px}}a{{color:#235942;text-underline-offset:4px}}
header{{background:#193f34;color:#fff;padding:26px 7%;border-radius:12px 12px 0 0}}small{{color:#d3ecc8}}
h1{{font:700 clamp(28px,6vw,40px)/1.4 serif;letter-spacing:.08em;margin:8px 0}}
article{{background:#fffefa;padding:12px 6%;border:1px solid #e4e3da}}
.line{{display:grid;grid-template-columns:64px minmax(0,1fr);gap:18px;padding:18px 0;border-bottom:1px solid #ebe9df}}
.line img{{width:100%;max-height:90px;object-fit:contain}}b{{font-size:14px}}p{{margin:4px 0;font:18px/1.95 "Yu Mincho","Hiragino Mincho ProN",serif;overflow-wrap:anywhere}}
figure{{text-align:center;margin:28px 0}}figure img{{max-width:100%;width:380px}}
@media(max-width:540px){{body{{padding:0 6px 28px}}article{{padding:6px 4%}}.line{{grid-template-columns:44px minmax(0,1fr);gap:10px}}p{{font-size:16px}}}}
</style><body id="top"><nav><a href="../index.html">← 部屋一覧へ</a><a href="../../{BOOK.as_posix()}">原版を開く</a></nav>
<main><header><small>{SYSTEM}　／　{KIND}</small><h1>{TITLE}</h1></header>
<article>{story}</article></main><footer><a href="../index.html">← 部屋一覧へ</a><a href="#top">冒頭へ ↑</a></footer></body></html>"""

def update_catalog(source):
    pos = source.index('[',source.index('const DATA='))
    rows, length = json.JSONDecoder().raw_decode(source[pos:])
    for ident,(title,date,body) in ROOMS.items():
        year = int(date) if date.isdigit() else None
        link = 'rooms/'+ident+'.html'
        existing = [r for r in rows if r['link']==link or r['room_id']==ident]
        entry = dict(room_id=ident,title=title,system=SYSTEM,kind=KIND,year=year,
                     created='2026年12月17日',date_key=[year or 0,0,0],confidence='high',link=link)
        if existing:
            if existing != [entry]:
                raise ValueError('同じIDの別の部屋があります '+title)
        elif any(r['title']==title or '壺算' in r['title'] for r in rows):
            raise ValueError('登録済みの卓名です '+title)
        else:
            rows.append(entry)
    source = source[:pos]+json.dumps(rows,ensure_ascii=False).replace('</','<\\/')+source[pos+length:]
    source = re.sub(r'(公開部屋 <b>)\d+',lambda m:m[1]+str(len(rows)),source,count=1)
    if '<option value="小説">' not in source:
        anchor = '<option value="ボスバトル">' if '<option value="ボスバトル">' in source else '<option value="セッション">'
        insert = source.index('</option>',source.index(anchor))+len('</option>')
        source = source[:insert]+'<option value="小説">小説 (0)</option>'+source[insert:]
    for field,name in [('system',SYSTEM),('kind',KIND),('kind','セッション')]:
        total = sum(r[field]==name for r in rows)
        source = re.sub(r'(<option value="'+name+'">'+name+r' \()\d+',lambda m:m[1]+str(total),source,count=1)
    return source


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as temp:
        temp.write(data)
    os.replace(temp.name,path)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply',action='store_true')
    args = parser.parse_args()
    changes = {}
    logs = set()
    for ident, values in ROOMS.items():
        page = ROOT/'rooms'/(ident+'.html')
        data = render_room(*values)
        logs.update(unquote(p) for p in re.findall(r'href="../../([^"]+)"',data))
        if page.exists():
            if page.read_text(encoding='utf8')!=data:
                raise ValueError('同名の別ページがあります '+str(page))
        else:
            changes[page]=(None,data.encode('utf8'))
    missing = [p for p in logs if not Path(p).is_file()]
    if missing or len(logs)!=1:
        raise ValueError('リンク先を確認してください\n'+'\n'.join(missing))
    for path, transform in [(CATALOG,update_catalog)]:
        old=path.read_bytes()
        new=transform(old.decode('utf8'))
        if transform(new)!=new:
            raise ValueError('再検証エラー '+str(path))
        if old!=new.encode('utf8'):
            changes[path]=(old,new.encode('utf8'))
    print('独立ページ',len(ROOMS),'部屋 / 原版',len(logs),'件 / 変更対象',len(changes),'ファイル')
    for path in changes:
        print(path)
    if not changes or not args.apply:
        return
    backup = Path.home()/datetime.now().strftime('KaniBackup_%Y%m%d_%H%M%S_%f')
    backup.mkdir()
    print('バックアップ',backup)
    for file,(original,new) in changes.items():
        if original is not None:
            (backup/file.name).write_bytes(original)
    written = []
    try:
        for file,(original,new) in changes.items():
            if (file.read_bytes() if file.exists() else None)!=original:
                raise ValueError('作業中に変更されました '+str(file))
            atomic_write(file,new)
            written.append(file)
            if file.read_bytes()!=new:
                raise ValueError('書き込みエラー '+str(file))
    except Exception:
        for file in reversed(written):
            original,new = changes[file]
            if file.read_bytes()==new:
                if original is None:
                    file.unlink()
                else:
                    atomic_write(file,original)
        raise
    print('完了',CATALOG.resolve().as_uri())

if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as error:
        raise SystemExit(str(error))

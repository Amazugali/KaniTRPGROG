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
KIND='トレーラー'
POKE='ポケダンTRPG'
INFO={
 'trailer-home':('ホームラン・コンテスト',SYSTEM,KIND),
 'trailer-muzan':('無惨凶爪',SYSTEM,KIND),
 'trailer-pokedan':('ポケダンTRPG v0.14',POKE,'資料・管理')}
ROOMS={}
def row(title,items):
    return '<div class="row"><b>'+html.escape(title)+'</b><div>'+''.join(f'<a href="../../{quote(p.as_posix())}">{html.escape(label)}</a>' for p,label in items)+'</div></div>'
def block(entry,name):
    labels={'Caution':'注意事項','Summary':'概要','Trailer':'トレーラー','HO':'ハンドアウト','Rule':'ルール','Index':'目次','index':'目次','top':'トップ','charamake':'キャラメイク','rule':'ルール','world':'世界観','attack':'わざ','skill':'スキル','state':'状態','type':'タイプ','specialattack':'特殊攻撃','archetype':'アーキタイプ'}
    folder=entry.parent
    poke=(folder/'data/index.html').is_file()
    parts=[row(name,[(entry,'原版を開く')])]
    if poke:
        groups_main=[('遊び方',[('world','世界観'),('charamake','キャラメイク'),('rule','プレイルール')]),('データ',[('type','タイプ'),('archetype','アーキタイプ'),('skill','スキル'),('attack','わざ'),('specialattack','ヒッサツわざ'),('state','状態異常')])]
    else:
        groups_main=[('シナリオ',[('Trailer','トレーラー'),('Summary','概要'),('Caution','注意事項')]),('遊び方',[('Rule','ルール'),('HO','ハンドアウト')])]
    shown=set()
    for caption,items in groups_main:
        buttons=[]
        for stub,label in items:
            dest=folder/('data' if poke else 'page')/(stub+'.html')
            if dest.is_file():buttons.append((dest,label));shown.add(dest)
        if buttons:parts.append(row(caption,buttons))
    groups={}
    for f in sorted(entry.parent.rglob('*.html')):
        if f!=entry and f not in shown:
            folder=f.parent.relative_to(entry.parent).as_posix()
            groups.setdefault(folder,[]).append((f,labels.get(f.stem,f.stem)))
    parts.append('<details><summary>'+name+'のその他のページ</summary>')
    for folder,items in groups.items():
        key=folder.split('/')[-1]
        parts.append(row({'page':'各ページ','data':'各項目'}.get(key,labels.get(key,key)),items))
    return '\n'.join(parts+['</details>'])
import unicodedata,zipfile
BASE=Path('YGGDRASIL/TRAILER')
BOSSES={'delta':'エピソード：デルタ','krool':'キングクルールのふね','gold':'金ぴか','shadow3':'我らはカゲ３人組'}
def norm(v):
    return re.sub(r'[\W_]+','',unicodedata.normalize('NFKC',str(v)).lower())
def readtxt(p):
    raw=p.read_bytes()
    for enc in (['utf-16'] if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else ['utf-8-sig','cp932','euc_jp']):
        try:txt=raw.decode(enc).replace('\r\n','\n').replace('\r','\n').strip('\n')
        except UnicodeError:continue
        if txt.strip() and '\x00' not in txt:return txt
    raise ValueError('文字コードまたは本文を確認してください '+str(p))
def findtxt(key,name):
    paths=[]
    for root in (BASE,Path('YGGDRASIL/BOSS')/dict(delta='episodedelta',gold='gold',krool='KingK.Rool',shadow3='shadow3')[key]):
        for f in root.rglob('*'):
            if not f.is_file() or f.suffix.lower()!='.txt' or f.is_symlink():continue
            if root==BASE and norm(name) not in norm(f.relative_to(root)):continue
            if any(z in norm(f.stem) for z in ['ネタバレ','gm用','gm専用','解答','シナリオ本編','真相','パスワード','readme','あとがき']):continue
            paths.append(f)
    named=[f for f in paths if 'トレーラー' in norm(f.stem) or 'trailer' in norm(f.stem)]
    title=[f for f in paths if norm(name) in norm(f.stem)]
    choices=named or title or paths
    if len(choices)==1:return choices[0]
    if choices and len(set(readtxt(p) for p in choices))==1:return min(choices,key=lambda x:len(str(x)))
    print(name,'保留。--'+key+' "TXTのパス" で指定できます。',*[str(p) for p in paths],sep='\n')
    return None
BEGIN='<!-- boss-trailer:start -->'
END='<!-- boss-trailer:end -->'
def boss(name,p,src):
    txt=readtxt(p)
    fragment=BEGIN+'''<details style="margin:8px 0 22px;border:1px solid #c8dfc0;border-radius:9px;background:#f5faef">
<summary style="cursor:pointer;padding:13px 16px;font-weight:bold;color:#214c36">トレーラーを読む</summary>
<div style="margin:0 16px 18px;padding:16px 0 0;border-top:1px solid #c8dfc0;white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.95;tab-size:4">'''+html.escape(txt)+'''</div></details>'''+END
    if BEGIN in src and src.count(BEGIN)==src.count(END)==1:
        return src[:src.index(BEGIN)]+fragment+src[src.index(END)+len(END):]
    marker='<h2>セッションログ</h2>'
    if src.count(marker)!=1 or BEGIN in src or END in src or name not in src or 'トレーラーを読む' in src:
        raise ValueError('ページ構成を確認してください '+name)
    return src.replace(marker,fragment+'\n'+marker)
def prepare():
    for k,(title,system,kind) in INFO.items():
        if system==POKE:
            choices=[p for p in BASE.rglob('*.html') if 'ポケダン' in norm(p.stem) and (p.parent/'data/index.html').is_file()]
            if len(choices)!=1:raise ValueError('ポケダンの入口を特定できません '+str(choices))
            entry=choices[0]
            body=block(entry,'ルールブック')
        else:
            stem='homeruncontest' if k=='trailer-home' else 'muzankyousou'
            entry=BASE/stem/(stem+'.html')
            body=block(entry,'トレーラー')
        if not entry.is_file():raise ValueError('入口がありません '+str(entry))
        ROOMS[k]=[title,'年代不明',body]
def preview(docs):
    out=Path.home()/datetime.now().strftime('TrailerPreview_%Y%m%d_%H%M%S_%f')
    out.mkdir()
    links=[]
    for dest,(title,doc) in docs.items():
        path=out/'rooms'/dest.name
        path.parent.mkdir(exist_ok=True)
        path.write_text(doc.replace('../../YGGDRASIL/','https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/'),encoding='utf8')
        links.append(f'<div class="row"><div><a href="rooms/{dest.name}">{html.escape(title)}</a></div></div>')
    index=out/'index.html'
    index.write_text('<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>トレーラー確認用</title><style>'+STYLE+'</style><main><header><h1>トレーラーと資料</h1>確認用ページ</header><section><p>資料やログへのリンクは公開サイトを開きます。</p>'+''.join(links)+'</section></main></html>',encoding='utf8')
    print('プレビュー',index)
    if os.name=='nt':os.startfile(str(index))
STYLE = """
*{box-sizing:border-box}
body{margin:0;background:#f3f5f1;color:#23372e;font:16px/1.65 system-ui,Meiryo,sans-serif;border-top:6px solid #78bd45}
main{max-width:850px;margin:auto;padding:20px 16px 50px}
a{color:#285f34;text-underline-offset:4px}
nav{margin-bottom:18px;font-size:14px}
header{background:#193f34;color:#fff;padding:26px 6%;border-radius:12px 12px 0 0}
small{color:#d3ecc8}
h1{font-size:clamp(24px,5vw,34px);line-height:1.4;margin:10px 0;overflow-wrap:anywhere}
section{padding:14px 5% 24px;background:white;border:1px solid #d9e1d6;border-radius:0 0 12px 12px}
h2{font-size:17px;margin:6px 0 12px}
.row{display:flex;align-items:center;gap:14px;border-top:1px solid #dae3d9;padding:12px 0}
.row b{width:25%;font-size:14px;overflow-wrap:anywhere}
.row div{flex:1;display:flex;flex-wrap:wrap;gap:7px}
.row a{padding:9px 14px;border:1px solid #c8dfc0;border-radius:7px;background:#eff8ea;text-decoration:none;overflow-wrap:anywhere}
.row a:hover,.row a:focus-visible{background:#d4ebcb;text-decoration:underline}
summary{cursor:pointer;color:#285f34;padding:12px 0;font-weight:bold}details{margin-bottom:12px}
@media(max-width:580px){.row{display:block}.row b{display:block;width:auto;margin-bottom:7px}}
"""

def render_room(name, year, rows):
    date = year+'年' if year.isdigit() else year
    _,system,kind=next(v for v in INFO.values() if v[0]==name)
    title = html.escape(name)
    return f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜{system}</title><style>{STYLE}.row a:first-child{{background:#25613e;color:white}}.row a:first-child:hover{{background:#18452b}}</style></head>
<body><main>
<nav><a href="../index.html">← 部屋一覧へ戻る</a></nav>
<header><small>{system}　／　{kind}　／　{date}</small><h1>{title}</h1></header>
<section><h2>資料一覧</h2>
{rows}
</section></main></body></html>
"""

def update_catalog(source):
    pos = source.index('[',source.index('const DATA='))
    rows, length = json.JSONDecoder().raw_decode(source[pos:])
    for ident,(title,date,body) in ROOMS.items():
        year = int(date) if date.isdigit() else None
        link = 'rooms/'+ident+'.html'
        existing = [r for r in rows if r['link']==link or r['room_id']==ident]
        entry = dict(room_id=ident,title=title,system=INFO[ident][1],kind=INFO[ident][2],year=year,
                     created='2026年12月17日',date_key=[year or 0,0,0],confidence='high',link=link)
        if existing:
            if existing != [entry]:
                raise ValueError('同じIDの別の部屋があります '+title)
        elif any(r['title']==title for r in rows):
            raise ValueError('登録済みの卓名です '+title)
        else:
            rows.append(entry)
    source = source[:pos]+json.dumps(rows,ensure_ascii=False).replace('</','<\\/')+source[pos+length:]
    source = re.sub(r'(公開部屋 <b>)\d+',lambda m:m[1]+str(len(rows)),source,count=1)
    if '<option value="トレーラー">' not in source:
        anchor = '<option value="ボスバトル">' if '<option value="ボスバトル">' in source else '<option value="セッション">'
        insert = source.index('</option>',source.index(anchor))+len('</option>')
        source = source[:insert]+'<option value="トレーラー">トレーラー (0)</option>'+source[insert:]
    if '<option value="ポケダンTRPG">' not in source:
        idx=source.index('</select>',source.index('<select id="system"'))
        source=source[:idx]+'<option value="ポケダンTRPG">ポケダンTRPG (0)</option>'+source[idx:]
    for field,name in [('system',SYSTEM),('system',POKE),('kind',KIND),('kind','資料・管理')]:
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
    parser.add_argument('--preview',action='store_true')
    for k in BOSSES:parser.add_argument('--'+k,type=Path)
    args = parser.parse_args()
    if args.preview and args.apply:parser.error('--preview と --apply は別々に実行してください')
    changes = {}
    prepare()
    docs={}
    for k,name in BOSSES.items():
        p=getattr(args,k) or findtxt(k,name)
        if p is None:continue
        page=ROOT/'rooms'/('boss-'+k+'.html')
        old=page.read_bytes()
        src=old.decode('utf8')
        updated=boss(name,p,src)
        assert boss(name,p,updated)==updated
        docs[page]=(name,updated)
        print(name,'<-',p)
        if updated!=src:changes[page]=(old,updated.encode('utf8'))
    print('ボスバトル',len(docs),'/ 4 部屋')
    logs = set()
    for ident, values in ROOMS.items():
        page = ROOT/'rooms'/(ident+'.html')
        data = render_room(*values)
        docs[page]=(values[0],data)
        logs.update(unquote(p) for p in re.findall(r'href="../../([^"]+)"',data))
        if page.exists():
            if page.read_text(encoding='utf8')!=data:
                raise ValueError('同名の別ページがあります '+str(page))
        else:
            changes[page]=(None,data.encode('utf8'))
    missing = [p for p in logs if not Path(p).is_file()]
    if missing:
        raise ValueError('リンク先を確認してください\n'+'\n'.join(missing))
    for path, transform in [(CATALOG,update_catalog)]:
        old=path.read_bytes()
        new=transform(old.decode('utf8'))
        if transform(new)!=new:
            raise ValueError('再検証エラー '+str(path))
        if old!=new.encode('utf8'):
            changes[path]=(old,new.encode('utf8'))
    print('独立ページ',len(ROOMS),'部屋 / 新規部屋のリンク',len(logs),'件 / 変更対象',len(changes),'ファイル')
    for path in changes:
        print(path)
    if args.preview:preview(docs)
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

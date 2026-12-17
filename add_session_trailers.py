"""KaniTRPGROG 直下で実行。--preview で表示確認、--apply で反映。"""
import argparse,html,os,tempfile
from datetime import datetime
from pathlib import Path
TARGETS = [
    ('凍て付く世界', 'YGGDRASIL/TRAILER/【凍て付く世界】.txt', 'RIPfreshmeeting/rooms/feeder-1.html'),
    ('深淵を這うもの', 'YGGDRASIL/TRAILER/【深遠を這うもの】.txt', 'RIPfreshmeeting/rooms/feeder-2.html'),
    ('眠れる王', 'YGGDRASIL/TRAILER/【眠れる王】.txt', 'RIPfreshmeeting/rooms/feeder-3.html'),
    ('いぬですよろしくおねがいします', 'YGGDRASIL/TRAILER/いぬですよろしくおねがいします.txt', 'RIPfreshmeeting/rooms/session-4.html'),
]
def readtxt(p):
    raw=p.read_bytes()
    for enc in (['utf-16'] if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else ['utf-8-sig','cp932','euc_jp']):
        try:txt=raw.decode(enc).replace('\r\n','\n').replace('\r','\n').strip('\n')
        except UnicodeError:continue
        if txt.strip() and '\x00' not in txt:return txt
    raise ValueError('文字コードまたは本文を確認してください '+str(p))
BEGIN='<!-- session-trailer:start -->'
END='<!-- session-trailer:end -->'
def render(name,p,src):
    txt=readtxt(p)
    if not txt.lstrip().startswith('【卓名】'+name):
        raise ValueError('TXTの卓名を確認してください '+str(p))
    fragment=BEGIN+'''<details style="margin:8px 0 22px;border:1px solid #c8dfc0;border-radius:9px;background:#f5faef">
<summary style="cursor:pointer;padding:13px 16px;font-weight:bold;color:#214c36">トレーラーを読む</summary>
<div style="margin:0 16px 18px;padding:16px 0 0;border-top:1px solid #c8dfc0;white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.95;tab-size:4">'''+html.escape(txt)+'''</div></details>'''+END
    if 0 <= src.find(BEGIN) < src.find(END) and src.count(BEGIN)==src.count(END)==1:
        return src[:src.index(BEGIN)]+fragment+src[src.index(END)+len(END):]
    marker='<h2>セッションログ</h2>'
    if src.count(marker)!=1 or BEGIN in src or END in src or name not in src or 'トレーラーを読む' in src:
        raise ValueError('ページ構成を確認してください '+name)
    return src.replace(marker,fragment+'\n'+marker)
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
    index.write_text('<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>トレーラー確認用</title><style>'+STYLE+'</style><main><header><h1>通常卓のトレーラー</h1>確認用ページ</header><section><p>ログへのリンクは公開サイトを開きます。</p>'+''.join(links)+'</section></main></html>',encoding='utf8')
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

def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as temp:
        temp.write(data)
    os.replace(temp.name,path)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--preview',action='store_true')
    args=parser.parse_args()
    if args.apply and args.preview:parser.error('オプションはどちらか一つを指定してください')
    docs={}
    changes={}
    for name,txt,dest in TARGETS:
        p=Path(txt)
        if not p.exists():
            matches=[f for f in Path('YGGDRASIL/TRAILER').rglob('*.txt')
                     if f.name in {p.name,p.name.replace('深遠','深淵'),name+'.txt'}]
            if len(matches)!=1:raise ValueError('TXTを確認してください '+txt)
            p=matches[0]
        page=Path(dest)
        old=page.read_bytes()
        src=old.decode('utf8')
        new=render(name,p,src)
        if render(name,p,new)!=new:raise ValueError('再検証エラー '+name)
        docs[page]=(name,new)
        if src!=new:changes[page]=(old,new.encode('utf8'))
    print('確認済み 4 部屋 / 変更対象',len(changes),'ファイル')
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
    print('完了','通常卓のトレーラーを反映しました')

if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as error:
        raise SystemExit(str(error))

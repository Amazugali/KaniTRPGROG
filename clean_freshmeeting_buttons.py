"""KaniTRPGROG 直下で実行。引数なしは点検のみ。--apply でバックアップ後に反映。"""
import argparse, hashlib, os, re, tempfile, zipfile
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT=Path('RIPfreshmeeting/rooms')
BUTTONS={'forumminutefile':('save','テキスト出力'),
         'forumopen':('reopen','ミーティングを再開する'),
         'forumdel':('delete','削除する')}
URL=r'https?://(?:www\.)?freshmeeting\.com/'
ACTION=re.compile(URL+r'(?:forumminutefile|forumopen|forumdel)\.php\b',re.I)
ANCHOR=re.compile(r"""<a\s+href=["']"""+URL+r"""(forumminutefile|forumopen|forumdel)\.php\?f=([a-zA-Z0-9]+)["']\s*>\s*<img\s+src=["']"""+URL+r"""img/(save|reopen|delete)\.gif["'][^>]*>\s*<span>\s*([^<]+?)\s*</span>\s*</a>""",re.I)
def clean(header,ident):
    counts=Counter()
    def remove(m):
        key,room,icon,label=m.groups()
        if ident!=room or BUTTONS.get(key)!=(icon,label):return m[0]
        counts[key]+=1
        return ''
    if not ACTION.search(header):return header,counts
    def intro(m):
        content=ANCHOR.sub(remove,m[2])
        if content==m[2]:return m[0]
        content=re.sub(r'^\s*</a>\s*</span>\s*','',content,count=1)
        if re.fullmatch(r'(?:\s|&nbsp;|<br\s*/?>|</?p>)*',content,re.I):return ''
        return m[1]+content+m[3]
    result=re.sub(r"""(<div class=["']intro["']>)(.*?)(</div>)""",intro,header,flags=re.S)
    if ACTION.search(result) or any(v>1 for v in counts.values()):
        raise ValueError('想定外の操作欄 '+ident)
    if any(re.search(URL+'img/'+icon+r'\.gif',result,re.I) for icon,label in BUTTONS.values()):
        raise ValueError('アイコンを要確認 '+ident)
    return result,counts

def change(p,data):
    head,sep,tail=data.partition(b'</header>')
    new,counts=clean(head.decode('utf-8'),p.stem)
    if not counts:return data,counts
    if not sep or clean(new,p.stem)[0]!=new:raise ValueError('再検証エラー '+p.name)
    return new.encode('utf-8')+sep+tail,counts

def put(p,data):
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
        tmp=Path(f.name)
        f.write(data)
    try:os.replace(tmp,p)
    finally:
        if tmp.exists():tmp.unlink()

def digest(data):return hashlib.sha256(data).digest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    if not ROOT.is_dir():raise ValueError('KaniTRPGROG 直下で実行してください')
    plan={};counts=Counter();errors=[]
    for p in sorted(ROOT.glob('*.html')):
        if p.is_symlink():raise ValueError('シンボリックリンク '+str(p))
        data=p.read_bytes()
        try:new,n=change(p,data)
        except ValueError as e:
            errors.append(p.name+' '+str(e));continue
        if n:
            plan[p]=(digest(data),digest(new))
            counts.update(n)
    for key,(_,label) in BUTTONS.items():print(label,counts[key])
    print('変更対象',len(plan),'部屋 / ボタン',sum(counts.values()),'件')
    if errors:raise ValueError('変更せず停止しました\n'+'\n'.join(errors))
    if not plan:return
    if not args.apply:
        print('確認のみ。保存する場合は --apply を付けてください。');return
    backup=Path.home()/datetime.now().strftime('KaniButtons_%Y%m%d_%H%M%S_%f.zip')
    with zipfile.ZipFile(backup,'x',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
        for p in plan:z.write(p,p.as_posix())
    print('バックアップ',backup)
    with zipfile.ZipFile(backup) as z:
        for p,(old,_) in plan.items():
            if digest(z.read(p.as_posix()))!=old:raise ValueError('バックアップの照合失敗 '+p.name)
        written=[]
        try:
            for p,(old,expected) in plan.items():
                data=p.read_bytes()
                if digest(data)!=old:raise ValueError('作業中に変更されました '+p.name)
                new,_=change(p,data)
                if digest(new)!=expected:raise ValueError('変更内容の不一致 '+p.name)
                put(p,new);written.append(p)
                if digest(p.read_bytes())!=expected:raise ValueError('保存失敗 '+p.name)
        except BaseException:
            for p in reversed(written):
                if digest(p.read_bytes())==plan[p][1]:put(p,z.read(p.as_posix()))
            raise
    print('完了。対象ページの旧操作ボタンは残り0件です。')
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,zipfile.BadZipFile) as e:raise SystemExit(str(e))

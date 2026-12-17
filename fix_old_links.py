"""KaniTRPGROG 直下で実行。--apply で保存。"""
import argparse,html,os,re,tempfile
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
RULES={
  "RIPfreshmeeting/rooms/20220389e5078c.html": [
    [
      "https://www.freshmeeting.com/forumfile.php?f=20220389e5078c&i=ib13ae054",
      "shuumatsu_RPG/KrKr_Kent-Flan/s001_orange/log.html"
    ],
    [
      "https://www.freshmeeting.com/forumfile.php?f=20220389e5078c&i=ie0228ad9",
      "shuumatsu_RPG/HmRb_Kushami-Chernob727/s001_orange/log.html"
    ]
  ],
  "RIPfreshmeeting/rooms/20220955fd0b3c.html": [
    [
      "https://www.freshmeeting.com/forumfile.php?f=20220955fd0b3c&i=i5e2acbdc",
      "CoC/202209kakureoni/隠れ鬼_2022-09-10_1648.zip"
    ]
  ],
  "RIPfreshmeeting/rooms/20231226e261fd.html": [
    [
      "https://www.freshmeeting.com/forumfile.php?f=20231226e261fd&i=i6eee4267",
      "CoC/202312hisago/02_KrTt.html"
    ],
    [
      "https://www.freshmeeting.com/forumfile.php?f=20231226e261fd&i=i712bb4c0",
      "CoC/202312hisago/01_HmSvRb.html"
    ]
  ],
  "RIPfreshmeeting/rooms/201810ba8a88b2.html": [
    [
      "https://www.freshmeeting.com/forumindex.php?f=20181271a41b00",
      "RIPfreshmeeting/rooms/20181271a41b00.html"
    ]
  ],
  "RIPfreshmeeting/rooms/202305bc2747fc.html": [
    [
      "https://www.freshmeeting.com/forumindex.php?f=201807a037579a",
      "RIPfreshmeeting/rooms/201807a037579a.html"
    ]
  ]
}
def patch(src,rules):
    for url,dest in rules:
        rel=quote(os.path.relpath(dest,'RIPfreshmeeting/rooms').replace(os.sep,'/'))
        if not Path(dest).is_file() or not Path(dest).stat().st_size:raise ValueError('保管先がありません '+dest)
        pattern=r"""(?i)(<a\b[^>]*?\bhref\s*=\s*["'])(?:%s|%s)(["'][^>]*>)"""%(re.escape(url),re.escape(html.escape(url)))
        if 'shuumatsu_RPG/' in dest:
            def orange(m):
                return m[1]+rel+m[2]+re.sub(r'\.zip$', '（HTML）',m[3],flags=re.I)
            src,n=re.subn(pattern+r'([^<]*)',orange,src)
        else:
            src,n=re.subn(pattern,lambda m:m[1]+rel+m[2],src)
        if not n and rel not in src:raise ValueError('対象リンクを特定できません '+url)
    return src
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
    for file,rules in RULES.items():
        path=Path(file)
        old=path.read_bytes()
        new=patch(old.decode('utf8'),rules)
        if patch(new,rules)!=new:raise ValueError('再検証エラー '+file)
        if new.encode('utf8')!=old:changes[path]=(old,new.encode('utf8'))
    print('変更対象',len(changes),'ページ')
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
    print('完了','再監査してください')

if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as error:
        raise SystemExit(str(error))

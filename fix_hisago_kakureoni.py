"""KaniTRPGROG 直下で実行。--apply で保存。"""
import argparse,os,re,tempfile
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote
H='RIPfreshmeeting/rooms/20231226e261fd.html'
K='RIPfreshmeeting/rooms/20220955fd0b3c.html'
RULES={H:'CoC/202312hisago/03_DkRc.html', K:'CoC/202209kakureoni/converted_chatlog.html'}
def patch(src,dest):
    if not Path(dest).is_file() or not Path(dest).stat().st_size:raise ValueError('ログがありません '+dest)
    link='../../'+dest
    panel=re.findall(r'<!-- replay-links:begin -->.*?<!-- replay-links:end -->',src,re.S)
    if len(panel)!=1:raise ValueError('ログ欄を特定できません '+dest)
    old=panel[0]
    if dest==RULES[H]:
        if '03_DkRc.html' in old:
            if old.count(link)==1 and '>づけラビ</a>' in old:return src
            raise ValueError('づけラビの既存リンクを確認してください')
        if old.count('</ul>')!=1 or 'づけラビ' in old:raise ValueError('瓢のログ欄を確認してください')
        nl='\r\n' if '\r\n' in old else '\n'
        item='<li><a href="'+link+'" target="_blank" rel="noopener">づけラビ</a></li>'
        return src.replace(old,old.replace('</ul>','  '+item+nl+'  </ul>'))
    def replace(m):
        url=unquote(m[2]).replace('&amp;','&')
        if not (url.endswith('/CoC/202209kakureoni/隠れ鬼_2022-09-10_1648.zip') or url=='https://www.freshmeeting.com/forumfile.php?f=20220955fd0b3c&i=i5e2acbdc'):return m[0]
        label='📎 隠れ鬼（HTMLログ）' if '📎' in m[4] else '隠れ鬼（HTMLログ）'
        return m[1]+link+m[3]+label+'</a>'
    new=re.sub(r"""(<a\b[^>]*?\bhref=["'])([^"']+)(["'][^>]*>)([^<]*)</a>""",replace,src,flags=re.I)
    new=re.sub(r'(📎 隠れ鬼（HTMLログ）</a>)\s*<span class="filesize">\[[^<]+\]</span>',r'\1',new)
    if link not in new.split('<!-- replay-links:begin -->')[1].split('<!-- replay-links:end -->')[0] or '隠れ鬼_2022-09-10_1648.zip' in unquote(new):
        raise ValueError('隠れ鬼のリンクを確認してください')
    return new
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

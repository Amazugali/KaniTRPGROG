"""Run in KaniTRPGROG with --apply to update two link labels."""
import argparse
import os
import tempfile
from datetime import datetime
from pathlib import Path

page = Path('RIPfreshmeeting/rooms/session-13.html')
labels = {'IBO':'キリ（ボーボボ回）', 'W_B':'ウル（“タマ”・ボス模擬戦）'}

def update(data):
    for code, label in labels.items():
        prefix = f'202005lasttrust{code}.html">'.encode()
        old = prefix + code.encode() + b'</a>'
        new = prefix + label.encode() + b'</a>'
        if data.count(new) == 1 and old not in data:
            continue
        if data.count(old) != 1 or new in data:
            raise SystemExit('リンクを確認してください '+code)
        data = data.replace(old,new)
    return data

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply',action='store_true')
    args = parser.parse_args()
    original = page.read_bytes()
    edited = update(original)
    if original == edited:
        print('対応済み')
        return
    print(labels)
    if args.apply:
        backup = Path.home()/datetime.now().strftime('KaniBackup_%Y%m%d_%H%M%S_%f')
        backup.mkdir()
        (backup/page.name).write_bytes(original)
        with tempfile.NamedTemporaryFile(dir=page.parent,delete=False) as temp:
            temp.write(edited)
        draft = Path(temp.name)
        try:
            if draft.read_bytes()!=edited or page.read_bytes()!=original:
                raise SystemExit('検証に失敗しました')
            os.replace(draft,page)
        finally:
            draft.unlink(missing_ok=True)
        print('更新完了。バックアップ',backup)

if __name__=='__main__':
    main()

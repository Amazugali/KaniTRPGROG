"""Run from KaniTRPGROG. Writes new CSV reports only."""
from pathlib import Path
from datetime import datetime
from functools import lru_cache
import hashlib, csv, re, html, os
from urllib.parse import urlsplit, unquote
from collections import defaultdict,Counter
T=Path('YGGDRASIL/TRAILER')
B=Path('YGGDRASIL/BOSS')
pairs=[
('エピソード：デルタ',B/'episodedelta',T/'【エピソード：デルタ】/log'),
('キングクルールのふね',B/'KingK.Rool',T/'【キングクルールのふね】/log'),
('我らはカゲ３人組',B/'shadow3',T/'【我らはカゲ３人組】/log'),
('金ぴか',B/'gold',T/'【金ぴか】/【金ぴか】'),
('ホームラン・コンテスト',T/'homeruncontest',T/'【+ホームラン・コンテスト+】v1.2/【 ホームラン・コンテスト 】v1.2'),
('無惨凶爪',T/'muzankyousou',T/'トレーラー【+無惨凶爪+】+/【 無惨凶爪 】')]
def tree(d):
    return {p.relative_to(d).as_posix():p for p in d.rglob('*') if p.is_file() and not p.is_symlink()}
def compare(a,b,entry):
    left,right=tree(a),tree(b)
    if entry:
        for data in (left,right):
            keys=[k for k in data if '/' not in k and k.lower().endswith('.html')]
            if len(keys)==1:data['<入口>']=data.pop(keys[0])
    return [(left.get(k),right.get(k)) for k in sorted(left.keys()|right.keys())]
@lru_cache(None)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def save(name,rows):
    with name.open('x',encoding='utf-8-sig',newline='') as f:
        csv.writer(f).writerows(rows)
def main():
    if not T.is_dir() or not B.is_dir():raise SystemExit('KaniTRPGROG 直下で実行してください')
    refs=defaultdict(set)
    for root in [Path(x) for x in ['RIPfreshmeeting','freshmeeting','YGGDRASIL','CoC']]:
        for p in root.rglob('*'):
            if p.suffix.lower() not in ('.html','.htm','.css') or not p.is_file():continue
            data=p.read_bytes()
            try:s=data.decode('utf-8-sig')
            except UnicodeError:s=data.decode('cp932','replace')
            for match in re.finditer(r"""(?:\b(?:href|src)\s*=\s*|url\(\s*)(?:"([^"]*)"|'([^']*)'|([^\s>)]*))""",s,re.I):
                raw=next((v for v in match.groups() if v),'')
                try:u=urlsplit(html.unescape(raw))
                except ValueError:continue
                if u.scheme or u.netloc or not u.path:continue
                path=unquote(u.path)
                if path.startswith('/KaniTRPGROG/'):path=path[len('/KaniTRPGROG/'):]
                elif path.startswith('/'):path=path.lstrip('/')
                else:path=p.parent/path
                refs[Path(os.path.normpath(path))].add(p)
    out=Path('trailer_check_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
    out.mkdir()
    summary=[['作品','HTML一致','HTML差異','片側のみ（HTML）','関連ファイル差異・片側のみ','比較先側の外部参照元数','備考']]
    rows=[['作品','種類','判定','基準側パス','比較先パス','基準側の参照元','比較先の参照元','比較先フォルダ外からの参照元','基準SHA256','比較先SHA256']]
    for i,(name,a,b) in enumerate(pairs):
        counts=Counter();external=set()
        for x,y in compare(a,b,i>=4):
            status=('比較先のみ' if not x else '基準側のみ' if not y else '一致' if sha(x)==sha(y) else '差異')
            kind='HTML' if (x or y).suffix.lower() in ('.html','.htm') else '関連ファイル'
            ext={p for p in refs[y] if b not in p.parents}
            external.update(ext)
            counts[kind,status]+=1
            fmt=lambda group:' | '.join(sorted(p.as_posix() for p in group))
            rows.append([name,kind,status,x and x.as_posix(),y and y.as_posix(),fmt(refs[x]),fmt(refs[y]),fmt(ext),x and sha(x),y and sha(y)])
        note='両側を比較' if a.is_dir() and b.is_dir() else 'フォルダ不足'
        row=[name,counts['HTML','一致'],counts['HTML','差異'],counts['HTML','基準側のみ']+counts['HTML','比較先のみ'],sum(n for (k,s),n in counts.items() if k!='HTML' and s!='一致'),len(external),note]
        summary.append(row)
        print(name,'HTML一致',row[1],'差異',row[2],'片側のみ',row[3],note)
    save(out/'summary.csv',summary)
    save(out/'details.csv',rows)
    print('結果',out.resolve())
    print('参照元は静的な相対リンク等の参考情報です。元ファイルは変更していません。')
if __name__=='__main__':main()

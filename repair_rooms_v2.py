"""KaniTRPGROG / RIPfreshmeeting. Preview by default. --apply to write."""
import sys,argparse,html,re,os,tempfile
from datetime import datetime
from pathlib import Path
from urllib.parse import quote,unquote,urlsplit
plan={'rooms/202312bc6d8448.html': ['壁壊し代行', [('YGGDRASIL/NOMAL/202312challengethewall/ウルフ\u3000最強の壁/converted_chatlog.html', 'ウルフ'), ('YGGDRASIL/NOMAL/202312challengethewall/キリシロImaji 最強の壁/converted_chatlog.html', 'キリシロImaji'), ('YGGDRASIL/NOMAL/202312challengethewall/スマあさづけ\u3000最強の壁/converted_chatlog.html', 'スマあさづけ'), ('YGGDRASIL/NOMAL/202312challengethewall/チヒロ\u3000最強の壁/converted_chatlog.html', 'チヒロ'), ('YGGDRASIL/NOMAL/202312challengethewall/ラバソ\u3000最強の壁/converted_chatlog.html', 'ラバソ'), ('YGGDRASIL/NOMAL/202312challengethewall/最強の壁\u3000SAVOカゲT/converted_chatlog.html', 'SAVOカゲT')]], 'rooms/202305cbba9fd7.html': ['開発室【ゴミはちゃんと分別しましょう】', [('YGGDRASIL/NOMAL/202305trash/01_Hm.html', 'はむ'), ('YGGDRASIL/NOMAL/202305trash/02_SvRbTt.html', 'さぼラバＴ'), ('YGGDRASIL/NOMAL/202305trash/03_SmDk.html', 'スマづけ'), ('YGGDRASIL/NOMAL/202305trash/04_KrCh.html', 'キリチヒ')]], 'rooms/20230245b59018.html': ['タイトル未定', [('YGGDRASIL/NOMAL/202303notitle/【SPICY JAM】チヒ/notitleC.html', '【SPICY JAM】チヒ'), ('YGGDRASIL/NOMAL/202303notitle/【Sisterhood】T/notitleT.html', '【Sisterhood】T'), ('YGGDRASIL/NOMAL/202303notitle/【if】ラバソ/【if】ラバソ.html', '【if】ラバソ'), ('YGGDRASIL/NOMAL/202303notitle/【クロを掴め】スマ/【クロを掴め】スマ.html', '【クロを掴め】スマ'), ('YGGDRASIL/NOMAL/202303notitle/【タイトル未定】はむ/notitleH.html', '【タイトル未定】はむ'), ('YGGDRASIL/NOMAL/202303notitle/【月下の雷鳴】ウル/notitleW.html', '【月下の雷鳴】ウル'), ('YGGDRASIL/NOMAL/202303notitle/【祭囃子の摩天楼】キリ/notitleI.html', '【祭囃子の摩天楼】キリ'), ('YGGDRASIL/NOMAL/202303notitle/【誰が為の六年】づけ/notitleA.html', '【誰が為の六年】づけ')]], 'rooms/202301ee754d16.html': ['顔モヒカンR', [('YGGDRASIL/NOMAL/202303facemcshootyR/A_facemcshootyR/facemcshootyRA.html', 'づけ'), ('YGGDRASIL/NOMAL/202303facemcshootyR/C_facemcshootyR/facemcshootyRC.html', 'チヒ'), ('YGGDRASIL/NOMAL/202303facemcshootyR/I_facemcshootyR/facemcshootyRI.html', 'キリ'), ('YGGDRASIL/NOMAL/202303facemcshootyR/K_facemcshootyR/facemcshootyRK.html', 'カゲ'), ('YGGDRASIL/NOMAL/202303facemcshootyR/R_facemcshootyR/facemcshootyRR.html', 'ラバ'), ('YGGDRASIL/NOMAL/202303facemcshootyR/T_facemcshootyR/facemcshootyRT.html', 'T'), ('YGGDRASIL/NOMAL/202303facemcshootyR/V_facemcshootyR/facemcshootyRV.html', 'SAVO'), ('YGGDRASIL/NOMAL/202303facemcshootyR/W_facemcshootyR/facemcshootyRW.html', 'ウル')]], 'rooms/2022072ed6c9c1.html': ['無敵の人更生計画', [('YGGDRASIL/NOMAL/202207muteki/mutekiC/mutekiC.html', 'チヒ'), ('YGGDRASIL/NOMAL/202207muteki/mutekiW/mutekiW.html', 'ウル')]], 'rooms/202206cc0659e4.html': ['リンゴ動物Ⅲ', [('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3A/ringodoubutu3A.html', 'づけ'), ('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3C/ringodoubutu3C.html', 'チヒ'), ('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3I/ringodoubutu3I.html', 'キリ'), ('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3K/ringodoubutu3K.html', 'カゲ'), ('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3RW/ringodoubutu3RW.html', 'ウルラバ'), ('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3S/ringodoubutu3S.html', 'スマ'), ('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3T/ringodoubutu3T.html', 'T'), ('YGGDRASIL/NOMAL/202207ringodoubutu3/ringodoubutu3V/ringodoubutu3V.html', 'SAVO')]], 'rooms/2022067fa36821.html': ['モヒカントラック（仮）', [('YGGDRASIL/NOMAL/202207tikitikimohin/A_tikitikimohin/tikitikimohinA.html', 'エザキ'), ('YGGDRASIL/NOMAL/202207tikitikimohin/H_tikitikimohin/tikitikimohinH.html', 'ハム・ケージ'), ('YGGDRASIL/NOMAL/202207tikitikimohin/K_tikitikimohin/tikitikimohinK.html', 'グレちゃん'), ('YGGDRASIL/NOMAL/202207tikitikimohin/R2_tikitikimohin/tikitikimohinR2.html', 'ケイレン'), ('YGGDRASIL/NOMAL/202207tikitikimohin/R_tikitikimohin/tikitikimohinR.html', 'キッド'), ('YGGDRASIL/NOMAL/202207tikitikimohin/S_tikitikimohin/tikitikimohinS.html', '枠と遠見'), ('YGGDRASIL/NOMAL/202207tikitikimohin/T_tikitikimohin/tikitikimohinT.html', '超人オリオン'), ('YGGDRASIL/NOMAL/202207tikitikimohin/V_tikitikimohin/tikitikimohinV.html', 'なくあ'), ('YGGDRASIL/NOMAL/202207tikitikimohin/W_tikitikimohin/tikitikimohinW.html', '鬼灯瑠璃')]], 'rooms/202204bac6611e.html': ['ペット探しの依頼です。', [('YGGDRASIL/NOMAL/202205pet/CV_pet/petCV.html', 'SAVOチヒ'), ('YGGDRASIL/NOMAL/202205pet/HT_pet/petHT.html', 'はむT'), ('YGGDRASIL/NOMAL/202205pet/RI_pet/petRI.html', 'ラバキリ'), ('YGGDRASIL/NOMAL/202205pet/SK_pet/petSK.html', 'カゲスマ'), ('YGGDRASIL/NOMAL/202205pet/Test_pet/petTest.html', 'テストプレイ・ウルフ')]], 'rooms/20220290ba5598.html': ['リンゴモヒカン', [('YGGDRASIL/NOMAL/202203ringomohikan/A_ringomohikan/ringomohikanA.html', 'づけ'), ('YGGDRASIL/NOMAL/202203ringomohikan/C_ringomohikan/ringomohikanC.html', 'チヒ'), ('YGGDRASIL/NOMAL/202203ringomohikan/I_ringomohikan/ringomohikanI.html', 'キリ'), ('YGGDRASIL/NOMAL/202203ringomohikan/K_ringomohikan/ringomohikanK.html', 'カゲ'), ('YGGDRASIL/NOMAL/202203ringomohikan/R_ringomohikan/ringomohikanR.html', 'ラバ'), ('YGGDRASIL/NOMAL/202203ringomohikan/S_ringomohikan/ringomohikanS.html', 'スマ'), ('YGGDRASIL/NOMAL/202203ringomohikan/T_ringomohikan/ringomohikanT.html', 'T'), ('YGGDRASIL/NOMAL/202203ringomohikan/V_ringomohikan/ringomohikanV.html', 'SAVO'), ('YGGDRASIL/NOMAL/202203ringomohikan/W_ringomohikan/ringomohikanW.html', 'ウル')]], 'rooms/202103ea791121.html': ['ネタバレ部屋【ダイハード・ザ・ストーム】', [('YGGDRASIL/NOMAL/202103thestorm/さぼチヒカゲラバ【ダイハード・ザ・ストーム】_v0.9.html', 'さぼチヒカゲラバ'), ('YGGDRASIL/NOMAL/202103thestorm/はむスマＴ【ダイハード・ザ・ストーム】_v0.9.html', 'はむスマＴ')]], 'rooms/202101a09f4a89.html': ['美しくありたい\u3000開発部屋', [('YGGDRASIL/NOMAL/202101tobebeautiful/01Wl_tobebeautiful/log.html', 'ウル'), ('YGGDRASIL/NOMAL/202101tobebeautiful/02Tt_tobebeautiful/log.html', 'Ｔ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/03Ch_tobebeautiful/log.html', 'チヒ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/04Sv_tobebeautiful/log.html', 'さぼ①'), ('YGGDRASIL/NOMAL/202101tobebeautiful/05Kr_tobebeautiful/log.html', 'キリ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/06Kg_tobebeautiful/log.html', 'カゲ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/07Sm_tobebeautiful/log.html', 'スマ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/08As_tobebeautiful/log.html', 'づけ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/09Rb_tobebeautiful/log.html', 'ラバ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/10Mm_tobebeautiful/log.html', 'マモ'), ('YGGDRASIL/NOMAL/202101tobebeautiful/11Sv_tobebeautiful/log.html', 'さぼ②')]], 'rooms/20200775f70a06.html': ['ネタバレ部屋【あの子がいた牢獄】', [('YGGDRASIL/NOMAL/202009prison/202009prisonC.html', 'チヒ'), ('YGGDRASIL/NOMAL/202009prison/202009prisonH.html', 'はむ'), ('YGGDRASIL/NOMAL/202009prison/202009prisonI.html', 'キリ'), ('YGGDRASIL/NOMAL/202009prison/202009prisonT.html', 'Ｔ'), ('YGGDRASIL/NOMAL/202009prison/202009prisonV.html', 'SAVO')]], 'rooms/20200654429153.html': ['ネタバレ部屋（姉）', [('YGGDRASIL/NOMAL/202007lovesister/202007lovesisterHSK.html', '第１回'), ('YGGDRASIL/NOMAL/202007lovesister/202007lovesisterVIC.html', '第２回'), ('YGGDRASIL/NOMAL/202007lovesister/202007lovesisterTRA.html', '第３回')]], 'rooms/202202c06efec1.html': ['命盟\u3000クリア部屋', [('CoC/202203meimei/命盟ラバソキリシロあさづけ.html', 'ラバソ・キリシロ・あさづけ')]], 'rooms/202112a21d46af.html': ['ジュブナイル感想部屋', [('CoC/202112Juvenile/あの日見たイブの夢/１走目チヒ編.html', 'あの日見たイブの夢・１走目チヒ編'), ('CoC/202112Juvenile/あの日見たイブの夢/２走目ラバ編.html', 'あの日見たイブの夢・２走目ラバ編'), ('CoC/202112Juvenile/あの日見たウィズの虹/１走目スマ編.html', 'あの日見たウィズの虹・１走目スマ編'), ('CoC/202112Juvenile/あの日見たウィズの虹/２走目づけ編.html', 'あの日見たウィズの虹・２走目づけ編'), ('CoC/202112Juvenile/あの日見たオズの国/１走目キリ編.html', 'あの日見たオズの国・１走目キリ編'), ('CoC/202112Juvenile/あの日見たオズの国/２走目はむ編.html', 'あの日見たオズの国・２走目はむ編'), ('CoC/202112Juvenile/君といたジュブナイル/はむづけラバ編.html', '君といたジュブナイル・はむづけラバ編'), ('CoC/202112Juvenile/君といたジュブナイル/スマチヒキリ編.html', '君といたジュブナイル・スマチヒキリ編')]], 'rooms/202109991c7165.html': ['二つの館 見学部屋', [('CoC/202110twopavilions/twopavilions.html', 'twopavilions'), ('CoC/202110twopavilions/twopavilions_1.html', 'twopavilions_1'), ('CoC/202110twopavilions/twopavilions_2.html', 'twopavilions_2'), ('CoC/202110twopavilions/twopavilions_3.html', 'twopavilions_3')]], 'rooms/2020071d76211d.html': ['空中ブランコ乗りのエリー ネタバレ部屋', [('CoC/202010trapeze/202006+ウルラバ+空中ブランコ乗りのエリー+全タブ.html', 'ウルラバ'), ('CoC/202010trapeze/202007+はむづけ+空中ブランコ乗りのエリー+全タブ.html', 'はむづけ'), ('CoC/202010trapeze/202008+SAVOチヒ+空中ブランコ乗りのエリー+全タブ.html', 'SAVOチヒ'), ('CoC/202010trapeze/空中ブランコ乗りのエリー+Tカゲ編.html', 'Tカゲ')]]}
parser=argparse.ArgumentParser()
parser.add_argument('--apply',action='store_true')
args=parser.parse_args()
root=Path.cwd()
rooms=root/'RIPfreshmeeting'
if not (rooms/'rooms').is_dir():sys.exit('Run from KaniTRPGROG root')
backup=Path.home()/('KaniBackup_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
def norm(u):
    p=unquote(urlsplit(html.unescape(u)).path).rstrip('/')
    return re.sub(r'^.*?/(YGGDRASIL|CoC)/',r'\1/',p)
rules={'rooms/202312bc6d8448.html': {'https://www.freshmeeting.com/forumfile.php?f=202312bc6d8448&amp;i=i3bde7976': 4, 'https://www.freshmeeting.com/forumfile.php?f=202312bc6d8448&amp;i=i712a0735': 0, 'https://www.freshmeeting.com/forumfile.php?f=202312bc6d8448&amp;i=i7d1adb74': 2, 'https://www.freshmeeting.com/forumfile.php?f=202312bc6d8448&amp;i=i7eded9a8': 1, 'https://www.freshmeeting.com/forumfile.php?f=202312bc6d8448&amp;i=id1ef9a94': 3, 'https://www.freshmeeting.com/forumfile.php?f=202312bc6d8448&amp;i=id99af230': 5}, 'rooms/202305cbba9fd7.html': {'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202305trash/%E3%81%95%E3%81%BC%E3%83%A9%E3%83%90%EF%BC%B4%E3%80%90%E3%82%B4%E3%83%9F%E3%81%AF%E3%81%A1%E3%82%83%E3%82%93%E3%81%A8%E5%88%86%E5%88%A5%E3%81%97%E3%81%BE%E3%81%97%E3%82%87%E3%81%86%E3%80%91.zip': 1, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202305trash/%E3%81%AF%E3%82%80%E3%80%90%E3%82%B4%E3%83%9F%E3%81%AF%E3%81%A1%E3%82%83%E3%82%93%E3%81%A8%E5%88%86%E5%88%A5%E3%81%97%E3%81%BE%E3%81%97%E3%82%87%E3%81%86%E3%80%91.zip': 0, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202305trash/%E3%82%AD%E3%83%AA%E3%83%81%E3%83%92%E3%80%90%E3%82%B4%E3%83%9F%E3%81%AF%E3%81%A1%E3%82%83%E3%82%93%E3%81%A8%E5%88%86%E5%88%A5%E3%81%97%E3%81%BE%E3%81%97%E3%82%87%E3%81%86%E3%80%91.zip': 3, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202305trash/%E3%82%B9%E3%83%9E%E3%81%A5%E3%81%91%E3%80%90%E3%82%B4%E3%83%9F%E3%81%AF%E3%81%A1%E3%82%83%E3%82%93%E3%81%A8%E5%88%86%E5%88%A5%E3%81%97%E3%81%BE%E3%81%97%E3%82%87%E3%81%86%E3%80%91.zip': 2}, 'rooms/20230245b59018.html': {'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i15fbdcf7': 1, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i1b757e29': 4, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i2178edbf': 0, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i2ef371e6': 6, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i3a986501': 7, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i42afe88d': 2, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i5add23b7': 7, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i5ffcb5b5': 5, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=i71f62c5d': 6, 'https://www.freshmeeting.com/forumfile.php?f=20230245b59018&amp;i=if777c098': 3}, 'rooms/2022072ed6c9c1.html': {'https://www.freshmeeting.com/forumfile.php?f=2022072ed6c9c1&amp;i=i0517cd23': 1, 'https://www.freshmeeting.com/forumfile.php?f=2022072ed6c9c1&amp;i=i10fcaf74': 0}, 'rooms/202103ea791121.html': {'https://www.freshmeeting.com/forumfile.php?f=202103ea791121&amp;i=i66a8dd5d': 1, 'https://www.freshmeeting.com/forumfile.php?f=202103ea791121&amp;i=ie3fd7f12': 0}, 'rooms/202101a09f4a89.html': {'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/01Wl_tobebeautiful': 0, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/02Tt_tobebeautiful': 1, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/03Ch_tobebeautiful': 2, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/04Sv_tobebeautiful': 3, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/05Kr_tobebeautiful': 4, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/06Kg_tobebeautiful': 5, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/07Sm_tobebeautiful': 6, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/08As_tobebeautiful': 7, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/09Rb_tobebeautiful': 8, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/10Mm_tobebeautiful': 9, 'https://amazugali.github.io/KaniTRPGROG/YGGDRASIL/NOMAL/202101tobebeautiful/11Sv_tobebeautiful': 10}, 'rooms/202202c06efec1.html': {'https://www.freshmeeting.com/forumfile.php?f=202202c06efec1&amp;i=i811bf79e': 0}, 'rooms/202112a21d46af.html': {'https://www.freshmeeting.com/forumfile.php?f=202112a21d46af&amp;i=i30bb848b': [4, 5], 'https://www.freshmeeting.com/forumfile.php?f=202112a21d46af&amp;i=i751c94e7': [0, 1], 'https://www.freshmeeting.com/forumfile.php?f=202112a21d46af&amp;i=ia90c6b0e': [6, 7], 'https://www.freshmeeting.com/forumfile.php?f=202112a21d46af&amp;i=id155c63f': [2, 3]}, 'rooms/2020071d76211d.html': {'https://www.freshmeeting.com/forumfile.php?f=2020071d76211d&amp;i=i2a63fbca': 0, 'https://www.freshmeeting.com/forumfile.php?f=2020071d76211d&amp;i=i5e2e67f6': 2, 'https://www.freshmeeting.com/forumfile.php?f=2020071d76211d&amp;i=i8e0a271c': 3, 'https://www.freshmeeting.com/forumfile.php?f=2020071d76211d&amp;i=if089bf90': 1}}
panel_re=re.compile(r'<!-- replay-links:begin -->.*?<!-- replay-links:end -->',re.S)
box_re=re.compile(r'<div style="margin:10px 0;padding:10px 12px;background:#eef8e8;border-left:4px solid #4b982a;overflow-wrap:anywhere"><strong>セッションログ（HTML）</strong><br>(.*?)</div>[ \t]*(?:\r?\n)?',re.S)
item=re.compile(r'<li>\s*<a\b[^>]*?href="([^"]+)"[^>]*>(.*?)</a>\s*</li>',re.S)
def patch(s,title,entries,f):
    head,sep,body=s.partition('</header>')
    m=re.search('<title>(.*?)</title>',head)
    if not sep or not m or ''.join(html.unescape(m[1]).split())!=''.join(html.unescape(title).split()):raise ValueError('header/title mismatch')
    nl='\r\n' if '\r\n' in head else '\n'
    paths=[p for p,l in entries]
    def remove_box(m):
        urls=re.findall(r'href="([^"]+)"',m[1])
        if not urls or any(norm(u) not in paths for u in urls):raise ValueError('custom links in upper box')
        return ''
    head=box_re.sub(remove_box,head)
    if 'セッションログ（HTML）' in head:raise ValueError('unknown upper box')
    panels=list(panel_re.finditer(head))
    if len(panels)>1:raise ValueError('multiple original panels')
    if not panels:
        if 'replay-links-panel' in head or 'セッションログ' in head:raise ValueError('unknown panel')
        pos=head.rfind('</div>')
        if pos<0:raise ValueError('missing header container')
        box=nl.join(['<!-- replay-links:begin -->','<div class="replay-links-panel" style="margin-top:10px;padding:10px 12px;background:#eef8e8;border-left:4px solid #4b982a;overflow-wrap:anywhere">','  <strong>セッションログ</strong>','  <ul style="margin:6px 0 0 1.2em;padding:0">','  </ul>','</div>','<!-- replay-links:end -->',''])
        head=head[:pos]+box+head[pos:]
    panel=panel_re.search(head)
    block=panel[0]
    if block.count('</ul>')!=1:raise ValueError('unexpected list')
    seen=set()
    updated=0
    def row(i):
        p,label=entries[i]
        seen.add(i)
        return '<li><a href="../../'+quote(p)+'" target="_blank" rel="noopener">'+html.escape(label)+'</a></li>'
    def change(m):
        nonlocal updated
        url=m[1]
        path=norm(url)
        if path in paths:
            i=paths.index(path)
            if i in seen: return ''
            seen.add(i)
            return m[0]
        idx=rules.get(f,{}).get(url)
        if idx is None:
            if path+'/log.html' in paths:idx=paths.index(path+'/log.html')
            else:return m[0]
        updated+=1
        if isinstance(idx,list):return ''.join(row(i) for i in idx if i not in seen)
        if idx in seen:return ''
        if m[2].lower().endswith('.zip'):return row(idx)
        seen.add(idx)
        return m[0].replace(url,'../../'+quote(paths[idx]),1)
    block=item.sub(change,block)
    missing=[i for i in range(len(paths)) if i not in seen]
    if missing:
        block=block.replace('</ul>',''.join(row(i) for i in missing)+nl+'  </ul>')
    urls=[norm(m[1]) for m in item.finditer(block)]
    if any(urls.count(p)!=1 for p in paths):raise ValueError('link count mismatch')
    new=head[:panel.start()]+block+head[panel.end():]+sep+body
    return new,updated,len(missing)
jobs=[];skips=0
for f,(title,entries) in plan.items():
    file=rooms/f
    try:
        for p,_ in entries:
            if not (root/p).is_file() or not (root/p).stat().st_size:raise ValueError('missing '+p)
        raw=file.read_bytes()
        new,n,k=patch(raw.decode('utf8'),title,entries,f)
        if patch(new,title,entries,f)!=(new,0,0):raise ValueError('validation failed')
        if new.encode('utf8')!=raw: jobs.append((file,raw,new.encode('utf8'),n+k))
        print(title,'updated',n,'added',k)
    except (OSError,ValueError) as e:
        skips+=1; print('SKIP',title,e)
print('Rooms:',len(jobs),'Links:',sum(x[3] for x in jobs),'Skipped:',skips)
if args.apply and jobs:
    backup.mkdir()
    print('Backup:',backup)
    for file,raw,_,_ in jobs:(backup/file.name).write_bytes(raw)
    for file,raw,new,_ in jobs:
        if file.read_bytes()!=raw:raise RuntimeError('Changed during repair: '+str(file))
        with tempfile.NamedTemporaryFile(dir=file.parent,delete=False) as tmp:tmp.write(new)
        os.replace(tmp.name,file)
        if file.read_bytes()!=new:raise RuntimeError(str(file))
    print('Done')
elif not args.apply:print('Preview only. Use --apply to write.')

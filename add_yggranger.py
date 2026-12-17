"""KaniTRPGROG 直下で実行。--apply を付けると反映。"""
import argparse
import json
import os
import re
import tempfile
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote

PAGE = r"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>鋼鉄戦隊ユグレンジャー｜セッションログ</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#101622;color:#f8f6ed;font:16px/1.6 system-ui,"Yu Gothic",Meiryo,sans-serif}
main{max-width:1020px;margin:auto;padding:0 20px 48px}
a{color:inherit;text-decoration:none}
nav,footer{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:14px;padding:19px 0}
nav span{color:#c1cde2}
header{position:relative;isolation:isolate;overflow:hidden;padding:36px 5% 44px;background:linear-gradient(116deg,#172945 30%,#224b78 68%,#122742);border:1px solid #43577b;border-radius:6px}
header:before{content:"";position:absolute;inset:0;background:repeating-conic-gradient(from 12deg at 86% 47%,#ffffff0e 0 7deg,transparent 7deg 16deg);z-index:-2}
header:after{content:"";position:absolute;inset:auto 0 0;height:8px;background:linear-gradient(105deg,#ff493b 22%,#3689ed 22% 41%,#fecb35 41% 60%,#42b883 60% 79%,#ff82b5 79%)}
.mark{position:absolute;right:3%;top:8%;width:24%;height:80%;background:linear-gradient(#fffbdc,#ffcb35 62%,#ff8525);clip-path:polygon(0 4%,35% 14%,50% 41%,65% 14%,100% 4%,61% 62%,50% 100%,39% 62%);z-index:-1}
h1{margin:0;line-height:1.15;transform:skew(-9deg);font-size:clamp(26px,7.4vw,76px);letter-spacing:-.055em;font-weight:1000;text-shadow:0 .055em #b12827,0 .11em #081129}
h1 small{display:block;color:#ffe267;letter-spacing:.15em;font-size:.43em;margin-bottom:7px}
header p{margin:24px 0 0;font:bold 12px monospace;letter-spacing:.16em;color:#d6e6ff}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:24px 0;align-items:start}
article{min-width:0;border-radius:5px;background:#f6f4ed;color:#151e30;overflow:hidden;box-shadow:0 5px 0 #080c16}
.cover{display:block}
.art{position:relative;isolation:isolate;overflow:hidden;background:linear-gradient(118deg,#0b162ade 7%,transparent 85%),var(--ink);color:white;padding:19px 18px;height:130px;border-top:5px solid var(--ink)}
.art:before{content:attr(data-n);position:absolute;right:8px;top:-20px;z-index:-1;font:italic 1000 147px/1.1 Arial,sans-serif;color:#ffffff38}
.art:after{content:"";position:absolute;inset:0;z-index:-2;background:repeating-linear-gradient(120deg,transparent 0 12px,#0001 12px 14px)}
h2{font-size:30px;letter-spacing:.04em;margin:0 0 6px}
.art span{font-size:13px;font-weight:bold}
.play{display:flex;justify-content:space-between;padding:14px 18px;font-weight:bold}
.play:after{content:"▶";color:var(--ink)}
.cover:hover .play,.cover:focus-visible .play{background:#ffe275}
.ghost{background:#192030;color:#b0b9c9;outline:1px dashed #657087;outline-offset:-2px;box-shadow:none}
.ghost .art{background:transparent;border-color:transparent;color:inherit}
.ghost .play:after{content:"—";color:inherit}
details{border-top:1px solid #d3d6dd;font-size:14px}
summary{cursor:pointer;padding:12px 18px;font-weight:bold}
.slot{border-top:1px solid #dadde1;padding:10px 12px}
.slot b{display:block;font-size:13px}
.slot div{display:flex;flex-wrap:wrap;gap:4px}
.slot a{padding:8px 4px;color:#12478c;text-decoration:underline;text-underline-offset:3px}
footer{border-top:1px solid #47516a}
nav a:hover,footer a:hover{text-decoration:underline}
a:focus-visible,summary:focus-visible{outline:3px solid #faac23;outline-offset:-3px}
@media(max-width:800px){.grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){main{padding:0 13px 24px}.grid{grid-template-columns:1fr;gap:14px;margin-top:16px}header{padding:26px 5% 30px}header p{font-size:10px;letter-spacing:.08em;margin-top:18px}.mark{height:60%;top:16%}.art{height:104px;padding:10px 16px}.art:before{font-size:120px}nav{font-size:12px}}
</style>
</head>
<body><main>
<nav><a href="../index.html">← 部屋一覧</a><span>鋼鉄のユグドラシル　／　セッション</span></nav>
<header><div class="mark" aria-hidden="true"></div><h1><small>鋼鉄戦隊</small>ユグレンジャー</h1><p>BLU-RAY BOX　/　セッションログ</p></header>
<div class="grid">
<article style="--ink:#cd312c"><a class="cover" href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9%E3%80%80%E3%82%A4%E3%83%83%E3%82%AD%E8%A6%8B%E7%94%A8.html"><div class="art" data-n="01"><h2>第一樹</h2><span>ブルーレイBOX</span></div><div class="play">イッキ見する</div></a><details><summary>各回のタブ別ログ（全7回）</summary>
<div class="slot"><b>第1回　2019/05/17 保存</b><div><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E5%85%A8%E3%82%BF%E3%83%96_20190517_012844.html">全タブ</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E4%BC%9A%E5%A0%B4_20190517_012941.html">会場</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E6%8E%A7%E5%AE%A4_20190517_012953.html">控室</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E8%A6%B3%E5%AE%A2%E5%B8%AD_20190517_013006.html">観客席</a></div></div>
<div class="slot"><b>第2回　2019/05/18 保存</b><div><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E5%85%A8%E3%82%BF%E3%83%96_20190518_015309.html">全タブ</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E4%BC%9A%E5%A0%B4_20190518_015325.html">会場</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E6%8E%A7%E5%AE%A4_20190518_015340.html">控室</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E8%A6%B3%E5%AE%A2%E5%B8%AD_20190518_015352.html">観客席</a></div></div>
<div class="slot"><b>第3回　2019/05/21 保存</b><div><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E5%85%A8%E3%82%BF%E3%83%96_20190521_002312.html">全タブ</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E4%BC%9A%E5%A0%B4_20190521_002331.html">会場</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E6%8E%A7%E5%AE%A4_20190521_002351.html">控室</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E8%A6%B3%E5%AE%A2%E5%B8%AD_20190521_002415.html">観客席</a></div></div>
<div class="slot"><b>第4回　2019/05/22 保存</b><div><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E5%85%A8%E3%82%BF%E3%83%96_20190522_003546.html">全タブ</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E4%BC%9A%E5%A0%B4_20190522_003600.html">会場</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E6%8E%A7%E5%AE%A4_20190522_003613.html">控室</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E8%A6%B3%E5%AE%A2%E5%B8%AD_20190522_003623.html">観客席</a></div></div>
<div class="slot"><b>第5回　2019/05/23 保存</b><div><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E5%85%A8%E3%82%BF%E3%83%96_20190523_011129.html">全タブ</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E4%BC%9A%E5%A0%B4_20190523_011141.html">会場</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E6%8E%A7%E5%AE%A4_20190523_011154.html">控室</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E8%A6%B3%E5%AE%A2%E5%B8%AD_20190523_011207.html">観客席</a></div></div>
<div class="slot"><b>第6回　2019/05/24 保存</b><div><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E5%85%A8%E3%82%BF%E3%83%96_20190524_012321.html">全タブ</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E4%BC%9A%E5%A0%B4_20190524_012334.html">会場</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E6%8E%A7%E5%AE%A4_20190524_012356.html">控室</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E8%A6%B3%E5%AE%A2%E5%B8%AD_20190524_012412.html">観客席</a></div></div>
<div class="slot"><b>第7回　2019/05/24 保存</b><div><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E5%85%A8%E3%82%BF%E3%83%96_20190524_224507.html">全タブ</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E4%BC%9A%E5%A0%B4_20190524_224521.html">会場</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E6%8E%A7%E5%AE%A4_20190524_224542.html">控室</a><a href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%B8%80%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E8%A6%B3%E5%AE%A2%E5%B8%AD_20190524_224555.html">観客席</a></div></div>
</details></article>
<article style="--ink:#1266bb"><a class="cover" href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%BA%8C%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX.html"><div class="art" data-n="02"><h2>第二樹</h2><span>ブルーレイBOX</span></div><div class="play">ログを読む</div></a></article>
<article class="ghost"><div class="art" data-n="03"><h2>第三樹</h2></div><div class="play">存在しません</div></article>
<article style="--ink:#af6700"><a class="cover" href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E5%9B%9B%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX%EF%BC%88%E5%88%9D%E5%9B%9E%E9%99%90%E5%AE%9A%E7%9B%A4%EF%BC%89.html"><div class="art" data-n="04"><h2>第四樹</h2><span>ブルーレイBOX（初回限定盤）</span></div><div class="play">ログを読む</div></a></article>
<article style="--ink:#00815f"><a class="cover" href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E4%BA%94%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E3%82%A6%E3%83%AB%E3%80%90%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC5%E6%A8%B9%E3%80%91_v0.9.html"><div class="art" data-n="05"><h2>第五樹</h2><span>ブルーレイBOX</span></div><div class="play">ログを読む</div></a></article>
<article style="--ink:#9c4186"><a class="cover" href="../../YGGDRASIL/CAMPAIN/yggranger/%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%E5%85%AD%E6%A8%B9_%E3%83%96%E3%83%AB%E3%83%BC%E3%83%AC%E3%82%A4BOX/%E9%8B%BC%E9%89%84%E6%88%A6%E9%9A%8A%E3%83%A6%E3%82%B0%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC%E7%AC%AC%EF%BC%96%E6%A8%B9.html"><div class="art" data-n="06"><h2>第六樹</h2><span>ブルーレイBOX</span></div><div class="play">ログを読む</div></a></article>
</div>
<footer><a href="../index.html">← 部屋一覧へ戻る</a><a href="../rooms/2022109f30b2d9.html">第六樹 開発室へ →</a></footer>
</main></body></html>
"""
archive = Path('RIPfreshmeeting')
catalog = archive / 'index.html'
room = archive / 'rooms/2022109f30b2d9.html'
page = archive / 'replays/yggranger.html'
entry = dict(room_id='yggranger', title='鋼鉄戦隊ユグレンジャー（全樹）',
             system='鋼鉄のユグドラシル', kind='セッション', year=2019,
             created='2019年5月〜', date_key=[2019,5,17], confidence='high',
             reasons=['第一樹の保存日'], link='replays/yggranger.html')

def update_catalog(source):
    start = source.index('const DATA=') + len('const DATA=')
    start = source.index('[',start)
    rows, end = json.JSONDecoder().raw_decode(source[start:])
    for row in rows:
        if row.get('link') == entry['link'] or row.get('room_id') == entry['room_id']:
            if row != entry:
                raise ValueError('同名の登録があります')
            return source
    pos = start + end - 1
    return source[:pos] + ',' + json.dumps(entry,ensure_ascii=False) + source[pos:]

def update_room(source):
    link = '../replays/yggranger.html'
    if link in source:
        return source
    start = source.index('<!-- replay-links:begin -->')
    end = source.index('<!-- replay-links:end -->',start)
    pos = source.index('</ul>',start,end)
    item = f'<li><a href="{link}">鋼鉄戦隊ユグレンジャー　全樹のログ一覧</a></li>'
    return source[:pos]+item+source[pos:]

def atomic_write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as tmp:
        tmp.write(data)
    os.replace(tmp.name,path)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    links=re.findall(r'href="(.*?)"',PAGE)
    logs={url for url in links if '/yggranger/' in url}
    if len(logs)!=33:
        raise ValueError('ログ件数が不正です')
    for url in set(links):
        target=(page.parent/unquote(url)).resolve()
        if not target.is_file():
            raise ValueError('リンク先が見つかりません '+str(target))
    changes={}
    if page.exists():
        if page.read_text(encoding='utf-8')!=PAGE:
            raise ValueError('既存ページの内容が異なります '+str(page))
    else:
        changes[page]=(None,PAGE.encode('utf8'))
    for path,update in [(catalog,update_catalog),(room,update_room)]:
        raw=path.read_bytes()
        new=update(raw.decode('utf8')).encode('utf8')
        if new!=raw:
            changes[path]=(raw,new)
    print('33件のログを確認。変更対象',len(changes),'ファイル')
    for path in changes:
        print(path)
    if not changes or not args.apply:
        return
    backup=Path.home()/datetime.now().strftime('KaniBackup_%Y%m%d_%H%M%S_%f')
    backup.mkdir()
    print('バックアップ',backup)
    for path,(old,new) in changes.items():
        if old is not None:
            (backup/path.name).write_bytes(old)
    written=[]
    try:
        for path,(old,new) in changes.items():
            if (path.read_bytes() if path.exists() else None)!=old:
                raise ValueError('実行中に変更されました '+str(path))
            atomic_write(path,new)
            written.append(path)
            if path.read_bytes()!=new:
                raise ValueError('書き込み確認エラー')
    except Exception:
        for path in reversed(written):
            old,new=changes[path]
            if path.read_bytes()==new:
                if old is None:
                    path.unlink()
                else:
                    atomic_write(path,old)
        raise
    print('反映完了',page.resolve().as_uri())

if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as error:
        raise SystemExit(str(error))

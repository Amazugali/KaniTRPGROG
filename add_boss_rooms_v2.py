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
ROOMS = {
  "boss-visitor": [
    "ボスバトル【裂空の訪問者】",
    "2020",
    "<div class=\"row\"><b>元加 枠（PL：スマブラの人）</b><div><a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/1.%E5%85%83%E5%8A%A0%20%E6%9E%A0%EF%BC%88PL%EF%BC%9A%EF%BD%BD%EF%BE%8F%EF%BE%8C%EF%BE%9E%EF%BE%97%E3%81%AE%E4%BA%BA%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/1.%E5%85%83%E5%8A%A0%20%E6%9E%A0%EF%BC%88PL%EF%BC%9A%EF%BD%BD%EF%BE%8F%EF%BE%8C%EF%BE%9E%EF%BE%97%E3%81%AE%E4%BA%BA%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/1.%E5%85%83%E5%8A%A0%20%E6%9E%A0%EF%BC%88PL%EF%BC%9A%EF%BD%BD%EF%BE%8F%EF%BE%8C%EF%BE%9E%EF%BE%97%E3%81%AE%E4%BA%BA%EF%BC%89/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/1.%E5%85%83%E5%8A%A0%20%E6%9E%A0%EF%BC%88PL%EF%BC%9A%EF%BD%BD%EF%BE%8F%EF%BE%8C%EF%BE%9E%EF%BE%97%E3%81%AE%E4%BA%BA%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>サギメカ・O・キニット（PL：チヒロ）</b><div><a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/2.%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%83%BBO%E3%83%BB%E3%82%AD%E3%83%8B%E3%83%83%E3%83%88%EF%BC%88PL%EF%BC%9A%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/2.%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%83%BBO%E3%83%BB%E3%82%AD%E3%83%8B%E3%83%83%E3%83%88%EF%BC%88PL%EF%BC%9A%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/2.%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%83%BBO%E3%83%BB%E3%82%AD%E3%83%8B%E3%83%83%E3%83%88%EF%BC%88PL%EF%BC%9A%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/2.%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%83%BBO%E3%83%BB%E3%82%AD%E3%83%8B%E3%83%83%E3%83%88%EF%BC%88PL%EF%BC%9A%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E8%A6%8B%E5%AD%A6.html\">見学</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/2.%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%83%BBO%E3%83%BB%E3%82%AD%E3%83%8B%E3%83%83%E3%83%88%EF%BC%88PL%EF%BC%9A%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>パイン・アップル（PL：マンモーニ）</b><div><a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/3.%E3%83%91%E3%82%A4%E3%83%B3%E3%83%BB%E3%82%A2%E3%83%83%E3%83%97%E3%83%AB%EF%BC%88PL%EF%BC%9A%E3%83%9E%E3%83%B3%E3%83%A2%E3%83%BC%E3%83%8B%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/3.%E3%83%91%E3%82%A4%E3%83%B3%E3%83%BB%E3%82%A2%E3%83%83%E3%83%97%E3%83%AB%EF%BC%88PL%EF%BC%9A%E3%83%9E%E3%83%B3%E3%83%A2%E3%83%BC%E3%83%8B%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/3.%E3%83%91%E3%82%A4%E3%83%B3%E3%83%BB%E3%82%A2%E3%83%83%E3%83%97%E3%83%AB%EF%BC%88PL%EF%BC%9A%E3%83%9E%E3%83%B3%E3%83%A2%E3%83%BC%E3%83%8B%EF%BC%89/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/3.%E3%83%91%E3%82%A4%E3%83%B3%E3%83%BB%E3%82%A2%E3%83%83%E3%83%97%E3%83%AB%EF%BC%88PL%EF%BC%9A%E3%83%9E%E3%83%B3%E3%83%A2%E3%83%BC%E3%83%8B%EF%BC%89/%E8%A6%8B%E5%AD%A6.html\">見学</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/3.%E3%83%91%E3%82%A4%E3%83%B3%E3%83%BB%E3%82%A2%E3%83%83%E3%83%97%E3%83%AB%EF%BC%88PL%EF%BC%9A%E3%83%9E%E3%83%B3%E3%83%A2%E3%83%BC%E3%83%8B%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>鳩羽つぐ・クレア・スタンリッチ（PL：SAVOIA）</b><div><a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/4.%E9%B3%A9%E7%BE%BD%E3%81%A4%E3%81%90%2C%E3%82%AF%E3%83%AC%E3%82%A2%E3%83%BB%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%AA%E3%83%83%E3%83%81%EF%BC%88PL%EF%BC%9ASAVOIA%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/4.%E9%B3%A9%E7%BE%BD%E3%81%A4%E3%81%90%2C%E3%82%AF%E3%83%AC%E3%82%A2%E3%83%BB%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%AA%E3%83%83%E3%83%81%EF%BC%88PL%EF%BC%9ASAVOIA%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/4.%E9%B3%A9%E7%BE%BD%E3%81%A4%E3%81%90%2C%E3%82%AF%E3%83%AC%E3%82%A2%E3%83%BB%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%AA%E3%83%83%E3%83%81%EF%BC%88PL%EF%BC%9ASAVOIA%EF%BC%89/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/4.%E9%B3%A9%E7%BE%BD%E3%81%A4%E3%81%90%2C%E3%82%AF%E3%83%AC%E3%82%A2%E3%83%BB%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%AA%E3%83%83%E3%83%81%EF%BC%88PL%EF%BC%9ASAVOIA%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>ゲルハムト・リヒター（PL：はむぱん）</b><div><a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/5.%E3%82%B2%E3%83%AB%E3%83%8F%E3%83%A0%E3%83%88%E3%83%BB%E3%83%AA%E3%83%92%E3%82%BF%E3%83%BC%EF%BC%88PL%EF%BC%9A%E3%81%AF%E3%82%80%E3%81%B1%E3%82%93%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/5.%E3%82%B2%E3%83%AB%E3%83%8F%E3%83%A0%E3%83%88%E3%83%BB%E3%83%AA%E3%83%92%E3%82%BF%E3%83%BC%EF%BC%88PL%EF%BC%9A%E3%81%AF%E3%82%80%E3%81%B1%E3%82%93%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/5.%E3%82%B2%E3%83%AB%E3%83%8F%E3%83%A0%E3%83%88%E3%83%BB%E3%83%AA%E3%83%92%E3%82%BF%E3%83%BC%EF%BC%88PL%EF%BC%9A%E3%81%AF%E3%82%80%E3%81%B1%E3%82%93%EF%BC%89/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/5.%E3%82%B2%E3%83%AB%E3%83%8F%E3%83%A0%E3%83%88%E3%83%BB%E3%83%AA%E3%83%92%E3%82%BF%E3%83%BC%EF%BC%88PL%EF%BC%9A%E3%81%AF%E3%82%80%E3%81%B1%E3%82%93%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>ショット・キルニア・雪向 咲（PL：キリシロ、ラバソ）</b><div><a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/6.%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%83%BB%E3%82%AD%E3%83%AB%E3%83%8B%E3%82%A2%2C%E9%9B%AA%E5%90%91%20%E5%92%B2%EF%BC%88PL%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%80%81%E3%83%A9%E3%83%90%E3%82%BD%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/6.%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%83%BB%E3%82%AD%E3%83%AB%E3%83%8B%E3%82%A2%2C%E9%9B%AA%E5%90%91%20%E5%92%B2%EF%BC%88PL%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%80%81%E3%83%A9%E3%83%90%E3%82%BD%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/6.%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%83%BB%E3%82%AD%E3%83%AB%E3%83%8B%E3%82%A2%2C%E9%9B%AA%E5%90%91%20%E5%92%B2%EF%BC%88PL%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%80%81%E3%83%A9%E3%83%90%E3%82%BD%EF%BC%89/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/6.%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%83%BB%E3%82%AD%E3%83%AB%E3%83%8B%E3%82%A2%2C%E9%9B%AA%E5%90%91%20%E5%92%B2%EF%BC%88PL%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%80%81%E3%83%A9%E3%83%90%E3%82%BD%EF%BC%89/%E8%A6%8B%E5%AD%A6.html\">見学</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/6.%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88%E3%83%BB%E3%82%AD%E3%83%AB%E3%83%8B%E3%82%A2%2C%E9%9B%AA%E5%90%91%20%E5%92%B2%EF%BC%88PL%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%80%81%E3%83%A9%E3%83%90%E3%82%BD%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>D-E-∀-T-H・ミノリ=ヤガミ（PL：ウルフ）</b><div><a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/7.D-E-%E2%88%80-T-H%2C%E3%83%9F%E3%83%8E%E3%83%AA%3D%E3%83%A4%E3%82%AC%E3%83%9F%EF%BC%88PL%EF%BC%9A%E3%82%A6%E3%83%AB%E3%83%95%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/7.D-E-%E2%88%80-T-H%2C%E3%83%9F%E3%83%8E%E3%83%AA%3D%E3%83%A4%E3%82%AC%E3%83%9F%EF%BC%88PL%EF%BC%9A%E3%82%A6%E3%83%AB%E3%83%95%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/7.D-E-%E2%88%80-T-H%2C%E3%83%9F%E3%83%8E%E3%83%AA%3D%E3%83%A4%E3%82%AC%E3%83%9F%EF%BC%88PL%EF%BC%9A%E3%82%A6%E3%83%AB%E3%83%95%EF%BC%89/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/7.D-E-%E2%88%80-T-H%2C%E3%83%9F%E3%83%8E%E3%83%AA%3D%E3%83%A4%E3%82%AC%E3%83%9F%EF%BC%88PL%EF%BC%9A%E3%82%A6%E3%83%AB%E3%83%95%EF%BC%89/%E8%A6%8B%E5%AD%A6.html\">見学</a> <a href=\"../../YGGDRASIL/BOSS/2020%2B04%E3%80%90%E8%A3%82%E7%A9%BA%E3%81%AE%E8%A8%AA%E5%95%8F%E8%80%85%E3%80%91/7.D-E-%E2%88%80-T-H%2C%E3%83%9F%E3%83%8E%E3%83%AA%3D%E3%83%A4%E3%82%AC%E3%83%9F%EF%BC%88PL%EF%BC%9A%E3%82%A6%E3%83%AB%E3%83%95%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>"
  ],
  "boss-mutria": [
    "ボスバトル【ミュートリア・ミューテーション】",
    "2023",
    "<div class=\"row\"><b>はむ・スマ・ラバ・Ｔ・づけ・カゲ（with キリ）</b><div><a href=\"../../YGGDRASIL/BOSS/202303mutria/mutriaHSRTAKI.html\">ログを読む</a></div></div>"
  ],
  "boss-krool": [
    "ボスバトル【キングクルールのふね】",
    "年代不明",
    "<div class=\"row\"><b>オリオン ／ １回目</b><div><a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E8%A6%8B%E5%AD%A6%E5%B8%AD.html\">見学席</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>オリオン ／ ２回目</b><div><a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%92%E5%9B%9E%E7%9B%AE/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%92%E5%9B%9E%E7%9B%AE/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%92%E5%9B%9E%E7%9B%AE/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%92%E5%9B%9E%E7%9B%AE/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%92%E5%9B%9E%E7%9B%AE/%E8%A6%8B%E5%AD%A6%E5%B8%AD.html\">見学席</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%92%E5%9B%9E%E7%9B%AE/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>キリシロ・チヒロ ／ １</b><div><a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E7%94%B2%E6%9D%BF.html\">甲板</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E8%A6%8B%E5%AD%A6%E5%B8%AD.html\">見学席</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>キリシロ・チヒロ ／ ２</b><div><a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E5%85%A8%E3%82%BF%E3%83%962.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E3%83%A1%E3%82%A4%E3%83%B32.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E7%94%B2%E6%9D%BF2.html\">甲板</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E8%A6%8B%E5%AD%A6%E5%B8%AD2.html\">見学席</a> <a href=\"../../YGGDRASIL/BOSS/KingK.Rool/%E3%82%AD%E3%83%B3%E3%82%B0%E3%82%AF%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E3%81%B5%E3%81%AD%EF%BC%88%EF%BC%B0%EF%BC%AC%EF%BC%9A%E3%82%AD%E3%83%AA%E3%82%B7%E3%83%AD%E3%83%81%E3%83%92%E3%83%AD%EF%BC%89/%E9%9B%91%E8%AB%872.html\">雑談</a></div></div>"
  ],
  "boss-delta": [
    "ボスバトル【エピソード：デルタ】",
    "年代不明",
    "<div class=\"row\"><b>第１部隊：ショーシャンクの空に／NEZ、ララ、サギメカ、枠 ／ １日目</b><div><a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E5%85%A8%E3%82%BF%E3%83%96%EF%BC%A0%EF%BC%91%E6%97%A5%E7%9B%AE.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E3%83%A1%E3%82%A4%E3%83%B3%EF%BC%A0%EF%BC%91%E6%97%A5%E7%9B%AE.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E4%BC%9A%E5%A0%B4%EF%BC%A0%EF%BC%91%E6%97%A5%E7%9B%AE.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E9%9B%91%E8%AB%87%EF%BC%A0%EF%BC%91%E6%97%A5%E7%9B%AE.html\">雑談</a></div></div>\n<div class=\"row\"><b>第１部隊：ショーシャンクの空に／NEZ、ララ、サギメカ、枠 ／ ２日目</b><div><a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E5%85%A8%E3%82%BF%E3%83%96%EF%BC%A0%EF%BC%92%E6%97%A5%E7%9B%AE.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E3%83%A1%E3%82%A4%E3%83%B3%EF%BC%A0%EF%BC%92%E6%97%A5%E7%9B%AE.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E4%BC%9A%E5%A0%B4%EF%BC%A0%EF%BC%92%E6%97%A5%E7%9B%AE.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E9%9B%91%E8%AB%87%EF%BC%A0%EF%BC%92%E6%97%A5%E7%9B%AE.html\">雑談</a></div></div>\n<div class=\"row\"><b>第２部隊：Fate／Pocket Monster</b><div><a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%92%E9%83%A8%E9%9A%8A%EF%BC%9AFate%EF%BC%8FPocket%20Monster/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%92%E9%83%A8%E9%9A%8A%EF%BC%9AFate%EF%BC%8FPocket%20Monster/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%92%E9%83%A8%E9%9A%8A%EF%BC%9AFate%EF%BC%8FPocket%20Monster/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%92%E9%83%A8%E9%9A%8A%EF%BC%9AFate%EF%BC%8FPocket%20Monster/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%92%E9%83%A8%E9%9A%8A%EF%BC%9AFate%EF%BC%8FPocket%20Monster/%E8%A6%B3%E5%AE%A2%E5%B8%AD.html\">観客席</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%92%E9%83%A8%E9%9A%8A%EF%BC%9AFate%EF%BC%8FPocket%20Monster/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>第１部隊 ／ 情報メモ（両日共通）</b><div><a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2%EF%BC%A0%EF%BC%91%E6%97%A5%E7%9B%AE.html\">１日目保存分</a> <a href=\"../../YGGDRASIL/BOSS/episodedelta/%E7%AC%AC%EF%BC%91%E9%83%A8%E9%9A%8A%EF%BC%9A%E3%82%B7%E3%83%A7%E3%83%BC%E3%82%B7%E3%83%A3%E3%83%B3%E3%82%AF%E3%81%AE%E7%A9%BA%E3%81%AB%EF%BC%8FNEZ%E3%80%81%E3%83%A9%E3%83%A9%E3%80%81%E3%82%B5%E3%82%AE%E3%83%A1%E3%82%AB%E3%80%81%E6%9E%A0/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2%EF%BC%A0%EF%BC%92%E6%97%A5%E7%9B%AE.html\">２日目保存分</a></div></div>"
  ],
  "boss-gold": [
    "ボスバトル【金ぴか】",
    "年代不明",
    "<div class=\"row\"><b>オリオン ／ １回目</b><div><a href=\"../../YGGDRASIL/BOSS/gold/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%91%E5%9B%9E%E7%9B%AE/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/gold/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%91%E5%9B%9E%E7%9B%AE/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/gold/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%91%E5%9B%9E%E7%9B%AE/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/gold/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%91%E5%9B%9E%E7%9B%AE/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/gold/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%91%E5%9B%9E%E7%9B%AE/%E8%A6%8B%E5%AD%A6%E5%B8%AD.html\">見学席</a> <a href=\"../../YGGDRASIL/BOSS/gold/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%91%E5%9B%9E%E7%9B%AE/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>オリオン ／ ２回目</b><div><a href=\"../../YGGDRASIL/BOSS/gold/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%EF%BC%92%E5%9B%9E%E7%9B%AE%EF%BC%88%E3%82%BF%E3%83%96%E3%81%94%E3%81%A8%E3%81%AE%E3%82%84%E3%81%A4%E3%81%AF%E3%83%AD%E3%82%B0%E7%B4%9B%E5%A4%B1%E3%81%97%E3%81%BE%E3%81%97%E3%81%9F%E3%80%81%E3%81%99%E3%81%84%E3%81%BE%E3%81%9B%E3%82%93%EF%BC%89.html\">ログを読む</a></div></div>\n<div class=\"row\"><b>ＰＬはむＴラバ</b><div><a href=\"../../YGGDRASIL/BOSS/gold/%EF%BC%B0%EF%BC%AC%E3%81%AF%E3%82%80%EF%BC%B4%E3%83%A9%E3%83%90/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/gold/%EF%BC%B0%EF%BC%AC%E3%81%AF%E3%82%80%EF%BC%B4%E3%83%A9%E3%83%90/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/gold/%EF%BC%B0%EF%BC%AC%E3%81%AF%E3%82%80%EF%BC%B4%E3%83%A9%E3%83%90/%E4%BC%9A%E5%A0%B4.html\">会場</a> <a href=\"../../YGGDRASIL/BOSS/gold/%EF%BC%B0%EF%BC%AC%E3%81%AF%E3%82%80%EF%BC%B4%E3%83%A9%E3%83%90/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/gold/%EF%BC%B0%EF%BC%AC%E3%81%AF%E3%82%80%EF%BC%B4%E3%83%A9%E3%83%90/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>"
  ],
  "boss-shadow3": [
    "ボスバトル【我らはカゲ３人組】",
    "年代不明",
    "<div class=\"row\"><b>アマト・カルナ</b><div><a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%A2%E3%83%9E%E3%83%88%E3%83%BB%E3%82%AB%E3%83%AB%E3%83%8A/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%A2%E3%83%9E%E3%83%88%E3%83%BB%E3%82%AB%E3%83%AB%E3%83%8A/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%A2%E3%83%9E%E3%83%88%E3%83%BB%E3%82%AB%E3%83%AB%E3%83%8A/%E5%8A%87%E5%A0%B4.html\">劇場</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%A2%E3%83%9E%E3%83%88%E3%83%BB%E3%82%AB%E3%83%AB%E3%83%8A/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%A2%E3%83%9E%E3%83%88%E3%83%BB%E3%82%AB%E3%83%AB%E3%83%8A/%E8%A6%B3%E5%AE%A2%E5%B8%AD.html\">観客席</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%A2%E3%83%9E%E3%83%88%E3%83%BB%E3%82%AB%E3%83%AB%E3%83%8A/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>オリオン</b><div><a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E5%8A%87%E5%A0%B4.html\">劇場</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E8%A6%B3%E5%AE%A2%E5%B8%AD.html\">観客席</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%AA%E3%83%AA%E3%82%AA%E3%83%B3/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>スマッシュボーム</b><div><a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%B9%E3%83%9E%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%A0/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%B9%E3%83%9E%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%A0/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%B9%E3%83%9E%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%A0/%E5%8A%87%E5%A0%B4.html\">劇場</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%B9%E3%83%9E%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%A0/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E3%82%B9%E3%83%9E%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%A0/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>\n<div class=\"row\"><b>糞ー糞糞の糞</b><div><a href=\"../../YGGDRASIL/BOSS/shadow3/%E7%B3%9E%E3%83%BC%E7%B3%9E%E7%B3%9E%E3%81%AE%E7%B3%9E/%E5%85%A8%E3%82%BF%E3%83%96.html\">全タブ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E7%B3%9E%E3%83%BC%E7%B3%9E%E7%B3%9E%E3%81%AE%E7%B3%9E/%E3%83%A1%E3%82%A4%E3%83%B3.html\">メイン</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E7%B3%9E%E3%83%BC%E7%B3%9E%E7%B3%9E%E3%81%AE%E7%B3%9E/%E5%8A%87%E5%A0%B4.html\">劇場</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E7%B3%9E%E3%83%BC%E7%B3%9E%E7%B3%9E%E3%81%AE%E7%B3%9E/%E6%83%85%E5%A0%B1%E3%83%A1%E3%83%A2.html\">情報メモ</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E7%B3%9E%E3%83%BC%E7%B3%9E%E7%B3%9E%E3%81%AE%E7%B3%9E/%E8%A6%B3%E5%AE%A2%E5%B8%AD.html\">観客席</a> <a href=\"../../YGGDRASIL/BOSS/shadow3/%E7%B3%9E%E3%83%BC%E7%B3%9E%E7%B3%9E%E3%81%AE%E7%B3%9E/%E9%9B%91%E8%AB%87.html\">雑談</a></div></div>"
  ],
  "boss-s": [
    "ボスバトル【“Ｓ”】",
    "年代不明",
    "<div class=\"row\"><b>スマはむカゲ</b><div><a href=\"../../YGGDRASIL/BOSS/%E3%83%9C%E3%82%B9%E3%83%90%E3%83%88%E3%83%AB%E3%80%90%E2%80%9C%EF%BC%B3%E2%80%9D%E3%80%91/%E3%82%B9%E3%83%9E%E3%81%AF%E3%82%80%E3%82%AB%E3%82%B2%E3%80%90%E2%80%9C%EF%BC%B3%E2%80%9D%E3%80%91/%E3%82%B9%E3%83%9E%E3%81%AF%E3%82%80%E3%82%AB%E3%82%B2%E3%80%90%E2%80%9C%EF%BC%B3%E2%80%9D%E3%80%91.html\">ログを読む</a></div></div>\n<div class=\"row\"><b>Ｔづけラバ</b><div><a href=\"../../YGGDRASIL/BOSS/%E3%83%9C%E3%82%B9%E3%83%90%E3%83%88%E3%83%AB%E3%80%90%E2%80%9C%EF%BC%B3%E2%80%9D%E3%80%91/%EF%BC%B4%E3%81%A5%E3%81%91%E3%83%A9%E3%83%90%E3%80%90%E2%80%9C%EF%BC%B3%E2%80%9D%E3%80%91/%EF%BC%B4%E3%81%A5%E3%81%91%E3%83%A9%E3%83%90%E3%80%90%E2%80%9C%EF%BC%B3%E2%80%9D%E3%80%91.html\">ログを読む</a></div></div>"
  ]
}
SYSTEM = '鋼鉄のユグドラシル'
KIND = 'ボスバトル'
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
.row b{width:40%;font-size:14px;overflow-wrap:anywhere}
.row div{flex:1;display:flex;flex-wrap:wrap;gap:7px}
.row a{padding:9px 14px;border:1px solid #c8dfc0;border-radius:7px;background:#eff8ea;text-decoration:none;overflow-wrap:anywhere}
.row a:hover,.row a:focus-visible{background:#d4ebcb;text-decoration:underline}
@media(max-width:580px){.row{display:block}.row b{display:block;width:auto;margin-bottom:7px}}
"""

def render_room(name, year, rows):
    date = year+'年' if year.isdigit() else year
    title = html.escape(name)
    return f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜{SYSTEM}</title><style>{STYLE}.row a:first-child{{background:#25613e;color:white}}.row a:first-child:hover{{background:#18452b}}</style></head>
<body><main>
<nav><a href="../index.html">← 部屋一覧へ戻る</a></nav>
<header><small>{SYSTEM}　／　{KIND}　／　{date}</small><h1>{title}</h1></header>
<section><h2>セッションログ</h2>
{rows}
</section></main></body></html>
"""

def update_catalog(source):
    pos = source.index('[',source.index('const DATA='))
    rows, length = json.JSONDecoder().raw_decode(source[pos:])
    for row in rows:
        if row['room_id'] in ROOMS or row['room_id']=='202305bc2747fc':
            row['kind'] = KIND
    for ident,(title,date,body) in ROOMS.items():
        year = int(date) if date.isdigit() else None
        link = 'rooms/'+ident+'.html'
        existing = [r for r in rows if r['link']==link or r['room_id']==ident]
        entry = dict(room_id=ident,title=title,system=SYSTEM,kind=KIND,year=year,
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
    if '<option value="ボスバトル">' not in source:
        anchor = '<option value="セッション">'
        insert = source.index('</option>',source.index(anchor))+len('</option>')
        source = source[:insert]+'<option value="ボスバトル">ボスバトル (0)</option>'+source[insert:]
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
            original = page.read_bytes()
            updated = original.replace('鋼鉄のユグドラシル　／　セッション　／'.encode(), '鋼鉄のユグドラシル　／　ボスバトル　／'.encode())
            if updated != original:
                changes[page] = (original,updated)
            if updated.decode('utf8').replace('\r\n','\n')!=data:
                raise ValueError('同名の別ページがあります '+str(page))
        else:
            changes[page]=(None,data.encode('utf8'))
    missing = [p for p in logs if not Path(p).is_file()]
    if missing or len(logs)!=108:
        raise ValueError('リンク先を確認してください\n'+'\n'.join(missing))
    for path, transform in [(CATALOG,update_catalog)]:
        old=path.read_bytes()
        new=transform(old.decode('utf8'))
        if transform(new)!=new:
            raise ValueError('再検証エラー '+str(path))
        if old!=new.encode('utf8'):
            changes[path]=(old,new.encode('utf8'))
    print('独立ページ',len(ROOMS),'部屋 / ログ',len(logs),'件 / 変更対象',len(changes),'ファイル')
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

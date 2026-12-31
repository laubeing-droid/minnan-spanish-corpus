#!/usr/bin/env python3
"""Local Offline Research Web Workbench Server (1592-1838 Early Hokkien Corpus).

Pure Python standard-library HTTP server (`http.server` + `sqlite3` + `json` + `urllib`)
that binds strictly to loopback (`127.0.0.1`), serves the 100% zero-CDN single-page UI
(`literature/tools/workbench_ui/index.html`), and provides fast REST JSON APIs + a
path-traversal-hardened local PNG page viewer over the sealed diplomatic corpus.

Strict invariants:
  - Read-only over all sealed diplomatic JSON/JSONL files, Wave 8 overlays, taxonomy,
    derived glosses, empirical audits, and thematic databases.
  - NEVER reads `UST.md`, `m4_assembled/`, `_external_refs/`, or Qing rhymebooks.
  - NEVER writes `.db` / `.sqlite3` cache files inside the git repository; all runtime
    SQLite index caches are stored strictly in `tempfile.gettempdir()` (or `:memory:`).
  - Zero external CDN dependencies.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import tempfile
import threading
import time
import unicodedata
import urllib.parse
import webbrowser
from collections import Counter
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple


REPO_ROOT = Path(__file__).resolve().parents[2]
TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_search as cs  # noqa: E402

UI_DIR = TOOLS_DIR / "workbench_ui"
UI_INDEX_PATH = UI_DIR / "index.html"
MANIFEST_PATH = REPO_ROOT / "corpus_index" / "corpus_manifest.json"
OVERLAY_PATH = REPO_ROOT / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl"
TAXONOMY_PATH = REPO_ROOT / "docs" / "qa_cross_audit" / "section_type_taxonomy.json"
GLOSS_DIR = REPO_ROOT / "derived_layers" / "spanish_latin_zh_glosses"
GLOSS_MANIFEST_PATH = GLOSS_DIR / "GLOSS_LAYER_MANIFEST.json"
AUDITS_DIR = REPO_ROOT / "docs" / "empirical_audits"
THEMATIC_DIR = REPO_ROOT / "docs" / "thematic_databases"
TILES_DIR = REPO_ROOT / "literature" / "tiles"

SERVER_SCHEMA_VERSION = "2.0.0"
ALLOWED_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
SAFE_SOURCE_RE = re.compile(r"^[A-Za-z0-9_.\-]+$")
SAFE_PAGE_RE = re.compile(r"^[1-9][0-9]{0,3}$")

# Curated Traditional/Variant -> Simplified folding map for CJK search parity
# (covers core corpus, philological, biblical, commercial, and modern-query Hanzi).
_TRAD_TO_SIMP_PAIRS: Tuple[Tuple[str, str], ...] = (
    ("實", "实"), ("錄", "录"), ("無", "无"), ("極", "极"), ("傳", "传"),
    ("覽", "览"), ("覧", "览"), ("窮", "穷"), ("寶", "宝"), ("鑑", "鉴"),
    ("鑒", "鉴"), ("華", "华"), ("語", "语"), ("辭", "辞"), ("詞", "词"),
    ("漢", "汉"), ("閩", "闽"), ("廣", "广"), ("廈", "厦"), ("門", "门"),
    ("臺", "台"), ("灣", "湾"), ("馬", "马"), ("呂", "吕"), ("國", "国"),
    ("學", "学"), ("書", "书"), ("經", "经"), ("禮", "礼"), ("義", "义"),
    ("聖", "圣"), ("靈", "灵"), ("神", "神"), ("愛", "爱"), ("親", "亲"),
    ("惡", "恶"), ("罰", "罚"), ("罪", "罪"), ("禱", "祷"), ("廟", "庙"),
    ("銀", "银"), ("錢", "钱"), ("銭", "钱"), ("銅", "铜"), ("錫", "锡"),
    ("鉛", "铅"), ("鐵", "铁"), ("鉄", "铁"), ("針", "针"), ("鍼", "针"),
    ("釘", "钉"), ("鎖", "锁"), ("劍", "剑"), ("剱", "剑"), ("劒", "剑"),
    ("鑿", "凿"), ("鑽", "钻"), ("鍋", "锅"), ("盤", "盘"), ("碗", "碗"),
    ("鹽", "盐"), ("醬", "酱"), ("麥", "麦"), ("菜", "菜"), ("藥", "药"),
    ("醫", "医"), ("魚", "鱼"), ("鳥", "鸟"), ("雞", "鸡"), ("鷄", "鸡"),
    ("龍", "龙"), ("鳳", "凤"), ("龜", "龟"), ("風", "风"), ("雲", "云"),
    ("電", "电"), ("霧", "雾"), ("凍", "冻"), ("熱", "热"), ("濕", "湿"),
    ("乾", "干"), ("幹", "干"), ("涼", "凉"), ("溫", "温"), ("頭", "头"),
    ("臉", "脸"), ("腳", "脚"), ("體", "体"), ("齒", "齿"), ("鬚", "须"),
    ("髮", "发"), ("發", "发"), ("聽", "听"), ("聼", "听"), ("見", "见"),
    ("視", "视"), ("覺", "觉"), ("識", "识"), ("說", "说"), ("話", "话"),
    ("講", "讲"), ("讀", "读"), ("寫", "写"), ("記", "记"), ("誌", "志"),
    ("註", "注"), ("釋", "释"), ("譯", "译"), ("論", "论"), ("議", "议"),
    ("辯", "辩"), ("證", "证"), ("驗", "验"), ("審", "审"), ("問", "问"),
    ("請", "请"), ("謝", "谢"), ("讓", "让"), ("稱", "称"), ("號", "号"),
    ("買", "买"), ("賣", "卖"), ("貨", "货"), ("價", "价"), ("稅", "税"),
    ("賬", "账"), ("帳", "账"), ("財", "财"), ("貴", "贵"), ("貧", "贫"),
    ("富", "富"), ("賞", "赏"), ("賜", "赐"), ("贈", "赠"), ("資", "资"),
    ("費", "费"), ("賃", "赁"), ("贖", "赎"), ("債", "债"), ("貸", "贷"),
    ("開", "开"), ("關", "关"), ("間", "间"), ("閉", "闭"), ("閒", "闲"),
    ("時", "时"), ("曆", "历"), ("歷", "历"), ("歲", "岁"), ("晝", "昼"),
    ("東", "东"), ("車", "车"), ("輪", "轮"), ("輕", "轻"), ("載", "载"),
    ("軍", "军"), ("陣", "阵"), ("陰", "阴"), ("陽", "阳"), ("階", "阶"),
    ("隊", "队"), ("際", "际"), ("險", "险"), ("隱", "隐"), ("隨", "随"),
    ("雖", "虽"), ("雙", "双"), ("雜", "杂"), ("難", "难"), ("離", "离"),
    ("電", "电"), ("靈", "灵"), ("靜", "静"), ("響", "响"), ("頁", "页"),
    ("頂", "顶"), ("項", "项"), ("順", "顺"), ("須", "须"), ("頓", "顿"),
    ("預", "预"), ("領", "领"), ("頗", "颇"), ("頻", "频"), ("題", "题"),
    ("顏", "颜"), ("額", "额"), ("願", "愿"), ("類", "类"), ("顧", "顾"),
    ("顯", "显"), ("飛", "飞"), ("飯", "饭"), ("飲", "饮"), ("飼", "饲"),
    ("飽", "饱"), ("飾", "饰"), ("餅", "饼"), ("養", "养"), ("餓", "饿"),
    ("餘", "余"), ("館", "馆"), ("驅", "驱"), ("驗", "验"), ("騎", "骑"),
    ("驚", "惊"), ("驛", "驿"), ("驟", "骤"), ("鮮", "鲜"), ("鯨", "鲸"),
    ("鴨", "鸭"), ("鴿", "鸽"), ("鵝", "鹅"), ("鶴", "鹤"), ("鷹", "鹰"),
    ("鹿", "鹿"), ("麗", "丽"), ("齊", "齐"), ("齋", "斋"), ("齡", "龄"),
    ("萬", "万"), ("與", "与"), ("為", "为"), ("爲", "为"), ("於", "于"),
    ("這", "这"), ("來", "来"), ("進", "进"), ("過", "过"), ("還", "还"),
    ("遠", "远"), ("運", "运"), ("邊", "边"), ("達", "达"), ("違", "违"),
    ("連", "连"), ("選", "选"), ("遷", "迁"), ("遺", "遗"), ("適", "适"),
    ("遲", "迟"), ("遙", "遥"), ("遞", "递"), ("鄰", "邻"), ("鄉", "乡"),
    ("鄭", "郑"), ("郵", "邮"), ("醫", "医"), ("採", "采"), ("釋", "释"),
    ("長", "长"), ("張", "张"), ("強", "强"), ("當", "当"), ("應", "应"),
    ("總", "总"), ("統", "统"), ("會", "会"), ("經", "经"), ("結", "结"),
    ("給", "给"), ("絕", "绝"), ("終", "终"), ("細", "细"), ("組", "组"),
    ("織", "织"), ("線", "线"), ("練", "练"), ("縣", "县"), ("紙", "纸"),
    ("紅", "红"), ("綠", "绿"), ("藍", "蓝"), ("黃", "黄"), ("紀", "纪"),
    ("約", "约"), ("級", "级"), ("納", "纳"), ("純", "纯"), ("紛", "纷"),
    ("素", "素"), ("紡", "纺"), ("索", "索"), ("累", "累"), ("緊", "紧"),
    ("繁", "繁"), ("繼", "继"), ("續", "续"), ("網", "网"), ("羅", "罗"),
    ("罷", "罢"), ("義", "义"), ("習", "习"), ("翻", "翻"), ("聯", "联"),
    ("聲", "声"), ("職", "职"), ("聰", "聪"), ("肅", "肃"), ("勝", "胜"),
    ("能", "能"), ("脈", "脉"), ("脫", "脱"), ("臘", "腊"), ("臉", "脸"),
    ("臨", "临"), ("舉", "举"), ("舊", "旧"), ("與", "与"), ("興", "兴"),
    ("艦", "舰"), ("艱", "艰"), ("節", "节"), ("範", "范"), ("草", "草"),
    ("莊", "庄"), ("華", "华"), ("萬", "万"), ("落", "落"), ("葉", "叶"),
    ("著", "著"), ("葬", "葬"), ("蒙", "蒙"), ("蓋", "盖"), ("蓮", "莲"),
    ("蔭", "荫"), ("薦", "荐"), ("薩", "萨"), ("薪", "薪"), ("藉", "藉"),
    ("藏", "藏"), ("藝", "艺"), ("蘇", "苏"), ("蘭", "兰"), ("處", "处"),
    ("虛", "虚"), ("號", "号"), ("虧", "亏"), ("蟲", "虫"), ("雖", "虽"),
    ("蝦", "虾"), ("蝕", "蚀"), ("融", "融"), ("螞", "妈"), ("蠶", "蚕"),
    ("蠻", "蛮"), ("衛", "卫"), ("衝", "冲"), ("補", "补"), ("裝", "装"),
    ("裏", "里"), ("裡", "里"), ("製", "制"), ("複", "复"), ("復", "复"),
    ("襲", "袭"), ("規", "规"), ("覽", "览"), ("親", "亲"), ("觀", "观"),
    ("計", "计"), ("訂", "订"), ("訊", "讯"), ("討", "讨"), ("訓", "训"),
    ("託", "托"), ("記", "记"), ("訟", "讼"), ("訪", "访"), ("設", "设"),
    ("許", "许"), ("訴", "诉"), ("診", "诊"), ("詞", "词"), ("詢", "询"),
    ("試", "试"), ("詩", "诗"), ("詰", "诘"), ("話", "话"), ("該", "该"),
    ("詳", "详"), ("誇", "夸"), ("認", "认"), ("誕", "诞"), ("誘", "诱"),
    ("語", "语"), ("誠", "诚"), ("誤", "误"), ("說", "说"), ("誰", "谁"),
    ("課", "课"), ("調", "调"), ("談", "谈"), ("請", "请"), ("諸", "诸"),
    ("諾", "诺"), ("謀", "谋"), ("謂", "谓"), ("謎", "谜"), ("謙", "谦"),
    ("講", "讲"), ("謝", "谢"), ("謠", "谣"), ("謹", "谨"), ("證", "证"),
    ("識", "识"), ("譜", "谱"), ("警", "警"), ("譯", "译"), ("議", "议"),
    ("護", "护"), ("譽", "誉"), ("讀", "读"), ("變", "变"), ("讓", "让"),
    ("讚", "赞"), ("貝", "贝"), ("貞", "贞"), ("負", "负"), ("財", "财"),
    ("貢", "贡"), ("貧", "贫"), ("貨", "货"), ("販", "贩"), ("貪", "贪"),
    ("貫", "贯"), ("責", "责"), ("貯", "贮"), ("貳", "贰"), ("貴", "贵"),
    ("貶", "贬"), ("買", "买"), ("貸", "贷"), ("費", "费"), ("貼", "贴"),
    ("貽", "贻"), ("貿", "贸"), ("賀", "贺"), ("賁", "贲"), ("賂", "赂"),
    ("賄", "贿"), ("資", "资"), ("賈", "贾"), ("賊", "贼"), ("賑", "赈"),
    ("賓", "宾"), ("賜", "赐"), ("賞", "赏"), ("賠", "赔"), ("賢", "贤"),
    ("賣", "卖"), ("賤", "贱"), ("賦", "赋"), ("質", "质"), ("賬", "账"),
    ("賭", "赌"), ("賴", "赖"), ("賺", "赚"), ("購", "购"), ("賽", "赛"),
    ("贊", "赞"), ("贈", "赠"), ("贏", "赢"), ("贖", "赎"), ("趨", "趋"),
    ("躍", "跃"), ("跡", "迹"), ("踐", "践"), ("踴", "踊"), ("踏", "踏"),
    ("蹟", "迹"), ("轉", "转"), ("軸", "轴"), ("輩", "辈"), ("輝", "辉"),
    ("輸", "输"), ("輯", "辑"), ("辦", "办"), ("辭", "辞"), ("農", "农"),
    ("迴", "回"), ("這", "这"), ("通", "通"), ("造", "造"), ("逢", "逢"),
    ("週", "周"), ("進", "进"), ("遇", "遇"), ("遍", "遍"), ("道", "道"),
    ("達", "达"), ("違", "违"), ("遙", "遥"), ("遜", "逊"), ("遞", "递"),
    ("遠", "远"), ("適", "适"), ("遭", "遭"), ("遮", "遮"), ("遲", "迟"),
    ("遷", "迁"), ("選", "选"), ("遺", "遗"), ("遼", "辽"), ("邁", "迈"),
    ("還", "还"), ("邊", "边"), ("邏", "逻"), ("鄧", "邓"), ("郵", "邮"),
    ("鄉", "乡"), ("鄰", "邻"), ("酒", "酒"), ("醬", "酱"), ("釀", "酿"),
    ("釋", "释"), ("鐘", "钟"), ("鍾", "钟"), ("鎮", "镇"), ("鏡", "镜"),
    ("鑑", "鉴"), ("鑄", "铸"), ("鑑", "鉴"), ("鍵", "键"), ("鍋", "锅"),
    ("錯", "错"), ("錄", "录"), ("錢", "钱"), ("錦", "锦"), ("錫", "锡"),
    ("錨", "锚"), ("鋼", "钢"), ("鋒", "锋"), ("鋪", "铺"), ("舖", "铺"),
    ("銷", "销"), ("鋁", "铝"), ("銅", "铜"), ("銘", "铭"), ("銀", "银"),
    ("銳", "锐"), ("鋭", "锐"), ("鐵", "铁"), ("釣", "钓"), ("鈕", "钮"),
    ("鈞", "钧"), ("鈴", "铃"), ("鉛", "铅"), ("鉤", "钩"), ("門", "门"),
    ("閃", "闪"), ("閉", "闭"), ("開", "开"), ("閏", "闰"), ("閒", "闲"),
    ("間", "间"), ("閔", "闵"), ("閘", "闸"), ("閣", "阁"), ("閥", "阀"),
    ("閨", "闺"), ("閩", "闽"), ("聞", "闻"), ("閱", "阅"), ("閻", "阎"),
    ("關", "关"), ("闡", "阐"), ("闢", "辟"), ("隊", "队"), ("陽", "阳"),
    ("陰", "阴"), ("陳", "陈"), ("陸", "陆"), ("際", "际"), ("障", "障"),
    ("鄰", "邻"), ("隨", "随"), ("險", "险"), ("隱", "隐"), ("隸", "隶"),
    ("隻", "只"), ("雙", "双"), ("雜", "杂"), ("雞", "鸡"), ("離", "离"),
    ("難", "难"), ("雲", "云"), ("電", "电"), ("霧", "雾"), ("露", "露"),
    ("霸", "霸"), ("靈", "灵"), ("青", "青"), ("靜", "静"), ("非", "非"),
    ("面", "面"), ("麵", "面"), ("革", "革"), ("鞋", "鞋"), ("韋", "韦"),
    ("韓", "韩"), ("韻", "韵"), ("響", "响"), ("頁", "页"), ("頂", "顶"),
    ("頃", "顷"), ("項", "项"), ("順", "顺"), ("須", "须"), ("頌", "颂"),
    ("預", "预"), ("頑", "顽"), ("頒", "颁"), ("頓", "顿"), ("頗", "颇"),
    ("領", "领"), ("頭", "头"), ("頻", "频"), ("顆", "颗"), ("題", "题"),
    ("額", "额"), ("顏", "颜"), ("願", "愿"), ("顛", "颠"), ("類", "类"),
    ("顧", "顾"), ("顯", "显"), ("個", "个"), ("箇", "个"), ("們", "们"),
    ("來", "来"), ("兩", "两"), ("幾", "几"), ("點", "点"), ("條", "条"),
    ("對", "对"), ("別", "别"), ("兒", "儿"), ("孫", "孙"), ("婦", "妇"),
    ("師", "师"), ("後", "后"), ("內", "内"), ("將", "将"), ("卻", "却"),
    ("眾", "众"), ("獨", "独"), ("盡", "尽"), ("滿", "满"), ("畢", "毕"),
    ("淺", "浅"), ("寬", "宽"), ("軟", "软"), ("災", "灾"), ("禍", "祸"),
    ("壽", "寿"), ("樂", "乐"), ("懼", "惧"), ("憂", "忧"), ("傷", "伤"),
    ("喪", "丧"), ("墳", "坟"), ("氣", "气"), ("權", "权"), ("勢", "势"),
    ("榮", "荣"), ("敗", "败"), ("勞", "劳"), ("紙", "纸"), ("筆", "笔"),
    ("硯", "砚"), ("畫", "画"), ("戲", "戏"), ("圖", "图"), ("檔", "档"),
    ("據", "据"), ("標", "标"), ("簽", "签"), ("庫", "库"), ("網", "网"),
    ("鏈", "链"), ("冊", "册"), ("欄", "栏"), ("濁", "浊"), ("異", "异"),
    ("補", "补"), ("單", "单"), ("數", "数"), ("牆", "墙"), ("橋", "桥"),
    ("島", "岛"), ("歐", "欧"), ("亞", "亚"), ("點", "点"), ("從", "从"),
    ("衆", "众"), ("豈", "岂"), ("麼", "么"), ("麽", "么"), ("媽", "妈"),
    ("啞", "哑"), ("唖", "哑"), ("無", "无"), ("沒", "没"), ("並", "并"),
    ("亂", "乱"), ("亞", "亚"), ("產", "产"), ("畝", "亩"), ("享", "享"),
    ("京", "京"), ("僅", "仅"), ("僕", "仆"), ("儀", "仪"), ("億", "亿"),
    ("價", "价"), ("優", "优"), ("儲", "储"), ("黨", "党"), ("蘭", "兰"),
    ("興", "兴"), ("軍", "军"), ("農", "农"), ("衝", "冲"), ("決", "决"),
    ("況", "况"), ("凍", "冻"), ("準", "准"), ("凈", "净"), ("淨", "净"),
    ("憑", "凭"), ("凱", "凯"), ("劃", "划"), ("劉", "刘"), ("則", "则"),
    ("剛", "刚"), ("創", "创"), ("刪", "删"), ("別", "别"), ("利", "利"),
    ("制", "制"), ("刷", "刷"), ("劑", "剂"), ("劍", "剑"), ("力", "力"),
    ("功", "功"), ("務", "务"), ("動", "动"), ("助", "助"), ("努", "努"),
    ("勵", "励"), ("勸", "劝"), ("勻", "匀"), ("匯", "汇"), ("區", "区"),
    ("醫", "医"), ("華", "华"), ("協", "协"), ("單", "单"), ("賣", "卖"),
    ("衛", "卫"), ("卻", "却"), ("卷", "卷"), ("廠", "厂"), ("廳", "厅"),
    ("歷", "历"), ("壓", "压"), ("厭", "厌"), ("厲", "厉"), ("參", "参"),
    ("叢", "丛"), ("只", "只"), ("叫", "叫"), ("台", "台"), ("號", "号"),
    ("嘆", "叹"), ("聽", "听"), ("啟", "启"), ("吳", "吴"), ("員", "员"),
    ("問", "问"), ("喚", "唤"), ("喪", "丧"), ("單", "单"), ("嚴", "严"),
    ("囑", "嘱"), ("四", "四"), ("回", "回"), ("國", "国"), ("圍", "围"),
    ("園", "园"), ("圓", "圆"), ("圖", "图"), ("團", "团"), ("聖", "圣"),
    ("場", "场"), ("塊", "块"), ("堅", "坚"), ("報", "报"), ("塗", "涂"),
    ("塞", "塞"), ("填", "填"), ("塵", "尘"), ("境", "境"), ("增", "增"),
    ("墨", "墨"), ("墮", "堕"), ("墳", "坟"), ("壁", "壁"), ("壇", "坛"),
    ("壓", "压"), ("壞", "坏"), ("壯", "壮"), ("壺", "壶"), ("壽", "寿"),
    ("夠", "够"), ("夢", "梦"), ("夥", "伙"), ("奪", "夺"), ("獎", "奖"),
    ("奮", "奋"), ("婦", "妇"), ("媽", "妈"), ("娛", "娱"), ("嬰", "婴"),
    ("學", "学"), ("孫", "孙"), ("實", "实"), ("寧", "宁"), ("審", "审"),
    ("寫", "写"), ("寬", "宽"), ("寵", "宠"), ("寶", "宝"), ("將", "将"),
    ("專", "专"), ("尋", "寻"), ("對", "对"), ("導", "导"), ("爾", "尔"),
    ("塵", "尘"), ("層", "层"), ("屬", "属"), ("岡", "冈"), ("島", "岛"),
    ("嶺", "岭"), ("嶽", "岳"), ("巔", "巅"), ("巓", "巅"), ("歲", "岁"),
    ("峽", "峡"), ("幣", "币"), ("師", "师"), ("帳", "账"), ("帶", "带"),
    ("幫", "帮"), ("幹", "干"), ("幾", "几"), ("庫", "库"), ("應", "应"),
    ("廟", "庙"), ("廢", "废"), ("廣", "广"), ("廳", "厅"), ("開", "开"),
    ("異", "异"), ("棄", "弃"), ("張", "张"), ("強", "强"), ("彈", "弹"),
    ("歸", "归"), ("當", "当"), ("錄", "录"), ("徑", "径"), ("從", "从"),
    ("復", "复"), ("徵", "征"), ("徹", "彻"), ("德", "德"), ("憶", "忆"),
    ("憂", "忧"), ("快", "快"), ("態", "态"), ("懷", "怀"), ("憐", "怜"),
    ("總", "总"), ("戀", "恋"), ("恆", "恒"), ("恥", "耻"), ("惡", "恶"),
    ("惱", "恼"), ("愛", "爱"), ("感", "感"), ("慈", "慈"), ("態", "态"),
    ("慮", "虑"), ("慶", "庆"), ("憂", "忧"), ("憑", "凭"), ("憲", "宪"),
    ("憶", "忆"), ("應", "应"), ("懷", "怀"), ("懸", "悬"), ("懼", "惧"),
    ("戲", "戏"), ("戰", "战"), ("戶", "户"), ("擴", "扩"), ("掃", "扫"),
    ("揚", "扬"), ("換", "换"), ("揮", "挥"), ("損", "损"), ("搖", "摇"),
    ("搜", "搜"), ("攜", "携"), ("攝", "摄"), ("攤", "摊"), ("據", "据"),
    ("擇", "择"), ("擊", "击"), ("擋", "挡"), ("擔", "担"), ("擁", "拥"),
    ("擬", "拟"), ("攏", "拢"), ("攔", "拦"), ("撥", "拨"), ("敵", "敌"),
    ("數", "数"), ("整", "整"), ("斂", "敛"), ("斷", "断"), ("於", "于"),
    ("無", "无"), ("時", "时"), ("書", "书"), ("會", "会"), ("曆", "历"),
    ("暫", "暂"), ("曉", "晓"), ("暖", "暖"), ("暗", "暗"), ("暢", "畅"),
    ("術", "术"), ("機", "机"), ("殺", "杀"), ("雜", "杂"), ("權", "权"),
    ("條", "条"), ("來", "来"), ("楊", "杨"), ("極", "极"), ("構", "构"),
    ("標", "标"), ("樣", "样"), ("樹", "树"), ("橋", "桥"), ("檢", "检"),
    ("檔", "档"), ("欄", "栏"), ("歡", "欢"), ("歲", "岁"), ("歸", "归"),
    ("殘", "残"), ("殺", "杀"), ("毀", "毁"), ("氣", "气"), ("漢", "汉"),
    ("湯", "汤"), ("溝", "沟"), ("溫", "温"), ("準", "准"), ("滅", "灭"),
    ("滯", "滞"), ("漁", "渔"), ("滿", "满"), ("漸", "渐"), ("潔", "洁"),
    ("潛", "潜"), ("潤", "润"), ("澤", "泽"), ("濟", "济"), ("濤", "涛"),
    ("濕", "湿"), ("瀉", "泻"), ("灣", "湾"), ("災", "灾"), ("為", "为"),
    ("烏", "乌"), ("無", "无"), ("煩", "烦"), ("熱", "热"), ("燈", "灯"),
    ("燒", "烧"), ("營", "营"), ("燭", "烛"), ("煙", "烟"), ("點", "点"),
    ("爐", "炉"), ("爛", "烂"), ("爭", "争"), ("為", "为"), ("爾", "尔"),
    ("牆", "墙"), ("牘", "牍"), ("牽", "牵"), ("犧", "牺"), ("狀", "状"),
    ("猶", "犹"), ("獨", "独"), ("獄", "狱"), ("獵", "猎"), ("獸", "兽"),
    ("獻", "献"), ("現", "现"), ("理", "理"), ("環", "环"), ("瓊", "琼"),
    ("產", "产"), ("畝", "亩"), ("畢", "毕"), ("略", "略"), ("畫", "画"),
    ("異", "异"), ("當", "当"), ("療", "疗"), ("癒", "愈"), ("發", "发"),
    ("盤", "盘"), ("盡", "尽"), ("監", "监"), ("盧", "卢"), ("眾", "众"),
    ("睜", "睁"), ("瞞", "瞒"), ("瞭", "了"), ("瞧", "瞧"), ("礦", "矿"),
    ("碼", "码"), ("確", "确"), ("礙", "碍"), ("禮", "礼"), ("禱", "祷"),
    ("禍", "祸"), ("福", "福"), ("離", "离"), ("種", "种"), ("稱", "称"),
    ("積", "积"), ("穩", "稳"), ("穀", "谷"), ("窮", "穷"), ("窺", "窥"),
    ("競", "竞"), ("筆", "笔"), ("築", "筑"), ("節", "节"), ("範", "范"),
    ("簡", "简"), ("簽", "签"), ("籌", "筹"), ("籃", "篮"), ("類", "类"),
    ("糧", "粮"), ("系", "系"), ("係", "系"), ("繫", "系"), ("約", "约"),
)

_TRAD_TO_SIMP_TABLE = str.maketrans({t: s for t, s in _TRAD_TO_SIMP_PAIRS})


def fold_hanzi(text: str) -> str:
    """Compact whitespace and fold Traditional/variant CJK forms to Simplified for search."""
    if not text:
        return ""
    return cs.normalize_hanzi(text).translate(_TRAD_TO_SIMP_TABLE)


# Explicit strict allowlist mapping every valid source_id (and canonical alias)
# to its local tile directory specification under `literature/tiles/`.
# Format: (relative_subdir, pattern_kind)
#   - "dhs":      `01_DHS/page_{page:04d}/pdf_{page:04d}_300dpi.png` (fallback `pdf_{page:04d}.png`)
#   - "300dpi":   `<subdir>/pdf_{page:04d}_300dpi.png` (fallback `pdf_{page:04d}.png`)
#   - "hab_vol":  `<subdir>/p{page:02d}.png` or `p{page:03d}.png` or `p{page:04d}.png`
#   - "pdf4":     `<subdir>/pdf_{page:04d}.png`
#   - "page4":    `<subdir>/page_{page:04d}.png`
SOURCE_TILE_MAP: Dict[str, Tuple[str, str]] = {
    "01_DHS_Hispanico_Sinicum": ("01_DHS", "dhs"),
    "01_DHS": ("01_DHS", "dhs"),
    "02_UB_Ms1027": ("02_UB_Ms1027", "300dpi"),
    "17_BNE_MSS6040": ("17_BNE_MSS6040", "pdf4"),
    "18_BNE_R33396": ("18_BNE_R33396", "pdf4"),
    "19_BnF_Chinois9276": ("19_BnF_Chinois9276", "pdf4"),
    "20_Angelica_Ms60": ("20_Angelica_Ms60", "pdf4"),
    "21_ONB_Sin282A_131DA152": ("21_ONB_131DA152", "pdf4"),
    "21_ONB_131DA152": ("21_ONB_131DA152", "pdf4"),
    "22_AUST_Tomo211": ("22_AUST_Tomo211", "300dpi"),
    "B02_ONB_101F7281": ("ext_B02_ONB_101F7281", "pdf4"),
    "B03_BAV_RiservaV73_1593": ("ext_B03_Doctrina1593", "page4"),
    "B05_AUST_Tomo214Bis": ("ext_B05_AUST214Bis", "pdf4"),
    "B06_AUST_Tomo216": ("ext_B06_AUST216", "pdf4"),
    "B08_Bayer_1730_v1": ("ext_B08_Bayer1730_v1", "pdf4"),
    "B08_Bayer_1730_v2": ("ext_B08_Bayer1730_v2", "pdf4"),
    "B09_Diaz_1643_Leiden": ("ext_B09_Diaz1643_Leiden", "pdf4"),
    "B09_Diaz_1643_SBB": ("ext_B09_Diaz1643_SBB", "pdf4"),
    "B10_Varo_1703": ("ext_B10_Varo1703", "pdf4"),
    "B12_Dyer_1838": ("ext_B12_Dyer1838", "pdf4"),
}

# Register all 14 HAB volumes (03_HAB_91.2_Extrav_01 .. 16_HAB_91.2_Extrav_14)
for _hab_idx in range(1, 15):
    _src_num = _hab_idx + 2
    _src_key = f"{_src_num:02d}_HAB_91.2_Extrav_{_hab_idx:02d}"
    SOURCE_TILE_MAP[_src_key] = (f"03_HAB_Extrav/vol{_hab_idx:02d}", "hab_vol")


def resolve_tile_path(
    source_id: str,
    page: int,
    tiles_root: Path = TILES_DIR,
) -> Tuple[Optional[Path], Optional[str]]:
    """Strictly validate `(source_id, page)` and resolve local PNG tile path.

    Returns `(path, error_code)`.
      - `error_code == "invalid_source"` or `"invalid_page"` -> HTTP 400
      - `error_code == "tile_not_found"` -> HTTP 404
      - `error_code is None` -> `path` is a verified existing PNG inside `tiles_root`
    """
    if not source_id or not SAFE_SOURCE_RE.match(source_id):
        return None, "invalid_source"
    if ".." in source_id or "/" in source_id or "\\" in source_id:
        return None, "invalid_source"
    spec = SOURCE_TILE_MAP.get(source_id)
    if spec is None:
        return None, "invalid_source"
    if not isinstance(page, int) or page < 1 or page > 9999:
        return None, "invalid_page"

    subdir_rel, kind = spec
    base_resolved = tiles_root.resolve()
    target_dir = (tiles_root / subdir_rel).resolve()
    if not target_dir.is_relative_to(base_resolved):
        return None, "invalid_source"

    candidates: List[Path] = []
    if kind == "dhs":
        pdir = target_dir / f"page_{page:04d}"
        candidates.extend([
            pdir / f"pdf_{page:04d}_300dpi.png",
            pdir / f"pdf_{page:04d}.png",
        ])
    elif kind == "300dpi":
        candidates.extend([
            target_dir / f"pdf_{page:04d}_300dpi.png",
            target_dir / f"pdf_{page:04d}.png",
        ])
    elif kind == "hab_vol":
        candidates.extend([
            target_dir / f"p{page:02d}.png",
            target_dir / f"p{page:03d}.png",
            target_dir / f"p{page:04d}.png",
            target_dir / f"pdf_{page:04d}.png",
        ])
    elif kind == "page4":
        candidates.append(target_dir / f"page_{page:04d}.png")
    else:
        candidates.append(target_dir / f"pdf_{page:04d}.png")

    for cand in candidates:
        try:
            resolved = cand.resolve()
        except OSError:
            continue
        if (
            resolved.is_relative_to(base_resolved)
            and resolved.suffix.lower() == ".png"
            and resolved.is_file()
        ):
            return resolved, None
    return None, "tile_not_found"


def _scan_available_tiles(tiles_root: Path) -> Dict[str, set[int]]:
    """Scan local tile filenames (metadata-only, NEVER reads image bytes) into a fast lookup set."""
    available: Dict[str, set[int]] = {}
    if not tiles_root.exists():
        return available
    pdf_re = re.compile(r"^pdf_(\d{4})(?:_300dpi)?\.png$", re.IGNORECASE)
    page_re = re.compile(r"^page_(\d{4})\.png$", re.IGNORECASE)
    hab_re = re.compile(r"^p(\d{2,4})\.png$", re.IGNORECASE)
    dhs_dir_re = re.compile(r"^page_(\d{4})$", re.IGNORECASE)

    # Deduplicate by (subdir, kind)
    dir_cache: Dict[Tuple[str, str], set[int]] = {}
    for source_id, (subdir_rel, kind) in SOURCE_TILE_MAP.items():
        key = (subdir_rel, kind)
        if key not in dir_cache:
            pages: set[int] = set()
            tdir = tiles_root / subdir_rel
            if tdir.is_dir():
                try:
                    with os.scandir(tdir) as it:
                        for entry in it:
                            name = entry.name
                            if kind == "dhs" and entry.is_dir():
                                m = dhs_dir_re.match(name)
                                if m:
                                    pnum = int(m.group(1))
                                    pdir = Path(entry.path)
                                    if (pdir / f"pdf_{pnum:04d}_300dpi.png").is_file() or (
                                        pdir / f"pdf_{pnum:04d}.png"
                                    ).is_file():
                                        pages.add(pnum)
                            elif kind == "hab_vol" and entry.is_file():
                                m = hab_re.match(name) or pdf_re.match(name)
                                if m:
                                    pages.add(int(m.group(1)))
                            elif kind == "page4" and entry.is_file():
                                m = page_re.match(name)
                                if m:
                                    pages.add(int(m.group(1)))
                            elif entry.is_file():
                                m = pdf_re.match(name)
                                if m:
                                    pages.add(int(m.group(1)))
                except OSError:
                    pass
            dir_cache[key] = pages
        available[source_id] = dir_cache[key]
    return available


def _make_citations(rec: Dict[str, Any]) -> Tuple[str, str]:
    """Generate clean Chicago-style and BibTeX citation strings for a corpus record."""
    title = rec.get("book_title") or rec.get("book_id") or ""
    year_disp = rec.get("year_display") or str(rec.get("year") or "")
    src = rec.get("source_id") or rec.get("book_id") or ""
    page = rec.get("pdf_page")
    folio = rec.get("folio_label") or ""
    entry_ref = rec.get("entry_ref") or ""
    folio_part = f" ({folio})" if folio else ""
    chicago = (
        f"{title} ({year_disp}), source {src}, PDF p. {page}{folio_part}, {entry_ref}. "
        f"Early Hokkien Diplomatic Corpus (1592-1838), record {rec.get('record_id', '')}."
    )
    bib_key = re.sub(r"[^A-Za-z0-9_]", "_", f"{src}_p{page}")
    safe_title = title.replace("{", "").replace("}", "")
    bibtex = (
        f"@misc{{{bib_key},\n"
        f"  title = {{{safe_title}}},\n"
        f"  year = {{{rec.get('year') or year_disp}}},\n"
        f"  note = {{Source {src}, PDF p. {page}{folio_part}, {entry_ref}, record {rec.get('record_id', '')}}}\n"
        f"}}"
    )
    return chicago, bibtex


def _compute_corpus_fingerprint(repo_root: Path) -> str:
    """Compute a short deterministic fingerprint over index/overlay/gloss manifests."""
    h = hashlib.sha256()
    h.update(SERVER_SCHEMA_VERSION.encode("utf-8"))
    for rel in (
        "corpus_index/corpus_manifest.json",
        "docs/qa_cross_audit/wave8_overlay_patches.jsonl",
        "docs/qa_cross_audit/section_type_taxonomy.json",
        "derived_layers/spanish_latin_zh_glosses/GLOSS_LAYER_MANIFEST.json",
    ):
        p = repo_root / rel
        if p.exists():
            h.update(rel.encode("utf-8"))
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


def _load_gloss_map(gloss_dir: Path) -> Dict[str, Dict[str, Any]]:
    """Load derived plain-Chinese gloss records indexed by `record_id`."""
    gloss_map: Dict[str, Dict[str, Any]] = {}
    if not gloss_dir.is_dir():
        return gloss_map
    for path in sorted(gloss_dir.glob("gloss_*.jsonl")):
        with path.open("r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                rid = obj.get("record_id")
                if rid:
                    gloss_map[str(rid)] = {
                        "zh_gloss_plain": obj.get("zh_gloss_plain") or "",
                        "expanded_western": obj.get("expanded_western") or "",
                        "gloss_confidence": obj.get("gloss_confidence") or "",
                        "gloss_provenance": obj.get("gloss_provenance") or "",
                        "lexical_hints_unreviewed": obj.get("lexical_hints_unreviewed") or "",
                        "candidate_translation": obj.get("candidate_translation") or "",
                        "translation_tier": obj.get("translation_tier") or "",
                        "verification_status": obj.get("verification_status") or "",
                    }
    return gloss_map


def _load_overlay_list(overlay_path: Path) -> List[Dict[str, Any]]:
    """Load all Wave 8A+8B overlay patch records in original order."""
    patches: List[Dict[str, Any]] = []
    if not overlay_path.is_file():
        return patches
    with overlay_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(obj, dict):
                patches.append(obj)
    return patches


class CorpusWorkbenchBackend:
    """Thread-safe read-only backend for the Local Offline Research Web Workbench."""

    def __init__(
        self,
        repo_root: Path = REPO_ROOT,
        cache_dir: Optional[Path] = None,
        in_memory: bool = False,
        tiles_dir: Optional[Path] = None,
    ) -> None:
        self.repo_root = repo_root.resolve()
        self.manifest_path = self.repo_root / "corpus_index" / "corpus_manifest.json"
        self.overlay_path = self.repo_root / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl"
        self.taxonomy_path = self.repo_root / "docs" / "qa_cross_audit" / "section_type_taxonomy.json"
        self.gloss_dir = self.repo_root / "derived_layers" / "spanish_latin_zh_glosses"
        self.gloss_manifest_path = self.gloss_dir / "GLOSS_LAYER_MANIFEST.json"
        self.audits_dir = self.repo_root / "docs" / "empirical_audits"
        self.thematic_dir = self.repo_root / "docs" / "thematic_databases"
        self.tiles_dir = (tiles_dir or (self.repo_root / "literature" / "tiles")).resolve()
        self.in_memory = in_memory

        # Ensure cache_dir is NEVER inside the git repository
        if cache_dir is not None:
            resolved_cache = cache_dir.resolve()
            if resolved_cache.is_relative_to(self.repo_root):
                raise ValueError("Runtime SQLite cache directory MUST NOT be inside the git repository.")
            self.cache_dir = resolved_cache
        else:
            self.cache_dir = Path(tempfile.gettempdir()) / "minnan_corpus_workbench_cache"

        self.fingerprint = _compute_corpus_fingerprint(self.repo_root)
        self.db_path: Optional[Path] = (
            None if in_memory else (self.cache_dir / f"workbench_index_{self.fingerprint}.sqlite3")
        )
        self._mem_conn: Optional[sqlite3.Connection] = None
        self._mem_lock = threading.Lock()
        self._db_ready_lock = threading.Lock()

        # Preload lightweight metadata & analytical JSONs
        self.manifest: Dict[str, Any] = self._read_json(self.manifest_path)
        self.taxonomy_doc: Dict[str, Any] = self._read_json(self.taxonomy_path)
        self.gloss_manifest: Dict[str, Any] = self._read_json(self.gloss_manifest_path)
        self.overlays_raw: List[Dict[str, Any]] = _load_overlay_list(self.overlay_path)
        self.overlay_by_id: Dict[str, Dict[str, Any]] = {
            str(p.get("patch_id")): p for p in self.overlays_raw if p.get("patch_id")
        }
        self.available_tiles: Dict[str, set[int]] = _scan_available_tiles(self.tiles_dir)
        self.book_alias_map: Dict[str, str] = self._build_book_alias_map()
        self.analytics_payload: Dict[str, Any] = self._build_analytics_payload()
        self.overview_payload: Dict[str, Any] = self._build_overview_payload()
        self.books_payload: Dict[str, Any] = self._build_books_payload()

        # Build or verify SQLite index immediately on startup
        self.ensure_sqlite_index()

    def _read_json(self, path: Path) -> Dict[str, Any]:
        if not path.is_file():
            return {}
        return json.loads(path.read_text(encoding="utf-8"))

    def _build_book_alias_map(self) -> Dict[str, str]:
        mapping: Dict[str, str] = {}
        for b in self.manifest.get("books", []):
            bid = b["book_id"]
            mapping[bid.lower()] = bid
            for alias in b.get("aliases", []):
                mapping[str(alias).lower()] = bid
            for sub in b.get("sub_source_ids", []):
                mapping[str(sub).lower()] = sub
        return mapping

    def has_tile(self, source_id: str, page: Any) -> bool:
        try:
            pnum = int(page)
        except (TypeError, ValueError):
            return False
        return pnum in self.available_tiles.get(source_id, set())

    def _open_db(self) -> sqlite3.Connection:
        if self.in_memory:
            assert self._mem_conn is not None
            return self._mem_conn
        assert self.db_path is not None
        conn = sqlite3.connect(str(self.db_path), timeout=30.0)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_schema(self, conn: sqlite3.Connection) -> None:
        conn.executescript(
            """
            PRAGMA journal_mode = WAL;
            PRAGMA synchronous = NORMAL;
            CREATE TABLE IF NOT EXISTS meta (
                key TEXT PRIMARY KEY,
                value TEXT
            );
            CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY,
                record_id TEXT NOT NULL UNIQUE,
                book_id TEXT NOT NULL,
                book_title TEXT NOT NULL,
                year INTEGER NOT NULL,
                year_display TEXT NOT NULL,
                source_id TEXT NOT NULL,
                pdf_page INTEGER NOT NULL,
                folio_label TEXT NOT NULL,
                canonical_section TEXT NOT NULL,
                raw_section_type TEXT NOT NULL,
                entry_ref TEXT NOT NULL,
                hanzi TEXT NOT NULL,
                hanzi_folded TEXT NOT NULL,
                romanization TEXT NOT NULL,
                rom_norm TEXT NOT NULL,
                gloss TEXT NOT NULL,
                gloss_norm TEXT NOT NULL,
                diplomatic_line TEXT NOT NULL,
                overlay_text TEXT,
                overlay_folded TEXT NOT NULL,
                overlay_norm TEXT NOT NULL,
                overlay_status TEXT NOT NULL,
                overlay_patch_id TEXT,
                zh_gloss_plain TEXT NOT NULL,
                zh_gloss_folded TEXT NOT NULL,
                expanded_western TEXT NOT NULL,
                expanded_norm TEXT NOT NULL,
                gloss_confidence TEXT NOT NULL,
                gloss_provenance TEXT NOT NULL,
                lexical_hints_unreviewed TEXT NOT NULL,
                candidate_translation TEXT NOT NULL,
                translation_tier TEXT NOT NULL,
                verification_status TEXT NOT NULL,
                dhs_m4_status TEXT,
                tone_category_json TEXT,
                tone_mark_decoded_json TEXT
            );
            CREATE INDEX IF NOT EXISTS idx_records_book ON records(book_id);
            CREATE INDEX IF NOT EXISTS idx_records_source ON records(source_id);
            CREATE INDEX IF NOT EXISTS idx_records_section ON records(canonical_section);
            CREATE INDEX IF NOT EXISTS idx_records_year ON records(year);
            CREATE INDEX IF NOT EXISTS idx_records_overlay_status ON records(overlay_status);
            """
        )

    def _populate_db(self, conn: sqlite3.Connection) -> int:
        gloss_map = _load_gloss_map(self.gloss_dir)
        insert_sql = """
            INSERT INTO records (
                id, record_id, book_id, book_title, year, year_display,
                source_id, pdf_page, folio_label, canonical_section, raw_section_type,
                entry_ref, hanzi, hanzi_folded, romanization, rom_norm,
                gloss, gloss_norm, diplomatic_line,
                overlay_text, overlay_folded, overlay_norm, overlay_status, overlay_patch_id,
                zh_gloss_plain, zh_gloss_folded, expanded_western, expanded_norm,
                gloss_confidence, gloss_provenance,
                lexical_hints_unreviewed, candidate_translation, translation_tier, verification_status,
                dhs_m4_status, tone_category_json, tone_mark_decoded_json
            ) VALUES (
                ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?,
                ?, ?, ?,
                ?, ?, ?, ?, ?,
                ?, ?, ?, ?,
                ?, ?,
                ?, ?, ?, ?,
                ?, ?, ?
            )
        """
        batch: List[Tuple[Any, ...]] = []
        count = 0
        for rec in cs.iter_all_records(
            repo_root=self.repo_root,
            overlay_path=self.overlay_path,
            taxonomy_path=self.taxonomy_path,
        ):
            count += 1
            rid = rec["record_id"]
            g = gloss_map.get(rid)
            zh_plain = g["zh_gloss_plain"] if g else ""
            exp_west = g["expanded_western"] if g else ""
            g_conf = g["gloss_confidence"] if g else ""
            g_prov = g["gloss_provenance"] if g else ""
            g_hints = g["lexical_hints_unreviewed"] if g else ""
            g_cand = g["candidate_translation"] if g else ""
            g_tier = g["translation_tier"] if g else ""
            g_verif = g["verification_status"] if g else ""
            ov_text = rec.get("overlay_text")
            tc_json = (
                json.dumps(rec["tone_category"], ensure_ascii=False)
                if rec.get("tone_category") is not None
                else None
            )
            td_json = (
                json.dumps(rec["tone_mark_decoded"], ensure_ascii=False)
                if rec.get("tone_mark_decoded") is not None
                else None
            )
            batch.append((
                count,
                rid,
                rec["book_id"],
                rec["book_title"],
                int(rec["year"]),
                rec["year_display"],
                rec["source_id"],
                int(rec["pdf_page"]),
                rec["folio_label"],
                rec["canonical_section"],
                rec["raw_section_type"],
                rec["entry_ref"],
                rec["hanzi"],
                fold_hanzi(rec["hanzi"]),
                rec["romanization"],
                cs.normalize_latin(rec["romanization"]),
                rec["gloss"],
                cs.normalize_latin(rec["gloss"]),
                rec["diplomatic_line"],
                ov_text,
                fold_hanzi(ov_text or ""),
                cs.normalize_latin(ov_text or ""),
                rec["overlay_status"],
                rec["overlay_patch_id"],
                zh_plain,
                fold_hanzi(zh_plain),
                exp_west,
                cs.normalize_latin(exp_west),
                g_conf,
                g_prov,
                g_hints,
                g_cand,
                g_tier,
                g_verif,
                rec.get("dhs_m4_status"),
                tc_json,
                td_json,
            ))
            if len(batch) >= 4000:
                conn.executemany(insert_sql, batch)
                batch.clear()
        if batch:
            conn.executemany(insert_sql, batch)
        conn.executemany(
            "INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)",
            [
                ("schema_version", SERVER_SCHEMA_VERSION),
                ("fingerprint", self.fingerprint),
                ("record_count", str(count)),
            ],
        )
        conn.commit()
        return count

    def ensure_sqlite_index(self) -> int:
        with self._db_ready_lock:
            if self.in_memory:
                if self._mem_conn is None:
                    conn = sqlite3.connect(":memory:", check_same_thread=False)
                    conn.row_factory = sqlite3.Row
                    self._create_schema(conn)
                    cnt = self._populate_db(conn)
                    self._mem_conn = conn
                    return cnt
                row = self._mem_conn.execute("SELECT value FROM meta WHERE key='record_count'").fetchone()
                return int(row["value"]) if row else 0

            assert self.db_path is not None
            if self.db_path.is_file():
                try:
                    conn = sqlite3.connect(str(self.db_path))
                    conn.row_factory = sqlite3.Row
                    meta = {r["key"]: r["value"] for r in conn.execute("SELECT key, value FROM meta")}
                    conn.close()
                    if (
                        meta.get("schema_version") == SERVER_SCHEMA_VERSION
                        and meta.get("fingerprint") == self.fingerprint
                        and int(meta.get("record_count", "0")) > 0
                    ):
                        return int(meta["record_count"])
                except sqlite3.Error:
                    pass

            self.cache_dir.mkdir(parents=True, exist_ok=True)
            tmp_path = self.cache_dir / f".tmp_{os.getpid()}_{int(time.time() * 1000)}.sqlite3"
            if tmp_path.exists():
                tmp_path.unlink()
            conn = sqlite3.connect(str(tmp_path))
            conn.row_factory = sqlite3.Row
            try:
                self._create_schema(conn)
                cnt = self._populate_db(conn)
            finally:
                conn.close()
            try:
                tmp_path.replace(self.db_path)
            except OSError:
                # On Windows another process may hold the target; fallback to using tmp_path cleanly
                self.db_path = tmp_path
            return cnt

    def close(self) -> None:
        if self._mem_conn is not None:
            with self._mem_lock:
                self._mem_conn.close()
                self._mem_conn = None

    def _build_overview_payload(self) -> Dict[str, Any]:
        ov_status = Counter(p.get("status", "UNKNOWN") for p in self.overlays_raw)
        ov_loops = Counter(p.get("loop", "UNKNOWN") for p in self.overlays_raw)

        canonical_sections = []
        tax_cats = {
            c["category"]: c for c in self.taxonomy_doc.get("canonical_categories", [])
        }
        sec_counts = self.manifest.get("canonical_section_counts", {})
        total_recs = max(1, int(self.manifest.get("total_records_indexed", 1)))
        for cat in cs.CANONICAL_SECTIONS:
            cnt = int(sec_counts.get(cat, 0))
            meta = tax_cats.get(cat, {})
            canonical_sections.append({
                "category": cat,
                "records": cnt,
                "pages": int(meta.get("pages", 0)),
                "share_pct": round(cnt * 100.0 / total_recs, 2),
                "description": meta.get("description", ""),
            })

        books_with_tiles = 0
        total_local_tiles = 0
        for b in self.manifest.get("books", []):
            subs = b.get("sub_source_ids") or [b["book_id"]]
            cnt = sum(len(self.available_tiles.get(s, set())) for s in subs)
            if cnt > 0:
                books_with_tiles += 1
                total_local_tiles += cnt

        return {
            "schema_version": SERVER_SCHEMA_VERSION,
            "year_span": self.manifest.get("year_span", "1592-1838"),
            "book_count": int(self.manifest.get("book_count", 19)),
            "total_source_files": int(self.manifest.get("total_source_files", 0)),
            "total_pages_indexed": int(self.manifest.get("total_pages_indexed", 0)),
            "total_records_indexed": int(self.manifest.get("total_records_indexed", 0)),
            "overlay_patch_count": len(self.overlays_raw),
            "overlay_exact_unique_bound": int(self.manifest.get("overlay_exact_unique_bound", 0)),
            "overlay_ambiguous_unbound": int(self.manifest.get("overlay_ambiguous_unbound", 0)),
            "overlay_attached_patches": int(self.manifest.get("overlay_attached_patches", 0)),
            "overlay_refused_patches": int(self.manifest.get("overlay_refused_patches", 0)),
            "total_overlaid_records": int(self.manifest.get("total_overlaid_records", 0)),
            "overlay_status_counts": dict(ov_status),
            "overlay_loop_counts": dict(ov_loops),
            "canonical_section_count": len(canonical_sections),
            "canonical_sections": canonical_sections,
            "dhs_v2_m4_integration": self.manifest.get("dhs_v2_m4_integration", {}),
            "derived_gloss_layer": self.gloss_manifest.get("corpus_totals", {}),
            "empirical_audits_count": len(self.analytics_payload.get("empirical_audits", [])),
            "thematic_databases_count": len(self.analytics_payload.get("thematic_databases", [])),
            "local_tiles": {
                "books_with_tiles": books_with_tiles,
                "total_tile_pages_available": total_local_tiles,
                "tiles_present": total_local_tiles > 0,
            },
            "l12_copyright_compliant": True,
            "offline_zero_cdn": True,
        }

    def _build_books_payload(self) -> Dict[str, Any]:
        gloss_by_book = {
            b["book_id"]: b for b in self.gloss_manifest.get("books", [])
        }
        books_out: List[Dict[str, Any]] = []
        for b in self.manifest.get("books", []):
            bid = b["book_id"]
            subs = b.get("sub_source_ids") or [bid]
            tile_pages = sum(len(self.available_tiles.get(s, set())) for s in subs)
            first_tile_source = None
            first_tile_page = None
            for s in subs:
                pset = self.available_tiles.get(s, set())
                if pset:
                    first_tile_source = s
                    first_tile_page = min(pset)
                    break
            ginfo = gloss_by_book.get(bid)
            books_out.append({
                "book_id": bid,
                "title": b["title"],
                "year": b["year"],
                "year_display": b["year_display"],
                "language_scope": b["language_scope"],
                "aliases": b.get("aliases", []),
                "sub_source_ids": subs,
                "file_count": b["file_count"],
                "pages_indexed": b["pages_indexed"],
                "records_indexed": b["records_indexed"],
                "overlaid_records": b["overlaid_records"],
                "canonical_section_counts": b.get("canonical_section_counts", {}),
                "content_sha256": b.get("content_sha256", ""),
                "has_tiles": tile_pages > 0,
                "tile_pages_available": tile_pages,
                "sample_tile_source": first_tile_source,
                "sample_tile_page": first_tile_page,
                "has_derived_gloss": ginfo is not None,
                "derived_gloss_records": ginfo["total_western_records"] if ginfo else 0,
                "derived_gloss_hint_coverage_pct": (
                    ginfo.get("hint_coverage_pct_not_accuracy", ginfo.get("semantic_gloss_coverage_pct", 0.0))
                    if ginfo
                    else 0.0
                ),
                "derived_gloss_semantic_pct": (
                    ginfo.get("hint_coverage_pct_not_accuracy", ginfo.get("semantic_gloss_coverage_pct", 0.0))
                    if ginfo
                    else 0.0
                ),
                "derived_gloss_verification_status": ginfo.get("verification_status") if ginfo else None,
                "derived_gloss_human_verified_count": int(ginfo.get("human_verified_count", 0)) if ginfo else 0,
            })
        timeline = sorted(books_out, key=lambda x: (x["year"], x["book_id"]))
        return {
            "book_count": len(books_out),
            "year_span": self.manifest.get("year_span", "1592-1838"),
            "books": books_out,
            "timeline": timeline,
        }

    def _build_analytics_payload(self) -> Dict[str, Any]:
        # Load Audit 01..04
        a1 = self._read_json(self.audits_dir / "AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.json")
        a2 = self._read_json(self.audits_dir / "AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.json")
        a3 = self._read_json(self.audits_dir / "AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.json")
        a4 = self._read_json(self.audits_dir / "AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.json")

        # Debate 1: b/m, l/n, g/ng across 1604-1838
        d1_rows: List[Dict[str, Any]] = []
        d1_src = a3.get("debate_1_voiced_stops_nasals_nasalization", {}).get("per_source", {})
        inv_src = a3.get("corpus_inventory", {}).get("romanized_sources", {})
        for sid, val in d1_src.items():
            ratios = val.get("ratios", {})
            d1_rows.append({
                "source_id": sid,
                "label": inv_src.get(sid, {}).get("label", sid),
                "year": val.get("year", 0),
                "total_tokens": val.get("total_tokens", 0),
                "b_over_bm_pct": ratios.get("b_over_bm_pct", 0.0),
                "l_over_ln_pct": ratios.get("l_over_ln_pct", 0.0),
                "g_over_gng_pct": ratios.get("g_over_gng_pct", 0.0),
                "total_stop_pct": ratios.get("total_stop_over_stop_plus_nasal_pct", 0.0),
                "explicit_nasalized_pct": val.get("explicit_nasalized_pct", 0.0),
                "is_duplicate_witness": sid == "01_DHS_v2_ink_qa",
            })
        d1_rows.sort(key=lambda r: (r["year"], r["source_id"]))

        # Debate 2: Checked codas -p/-t/-k/-h & nasal codas -m/-n/-ng
        d2_rows: List[Dict[str, Any]] = []
        d2_src = a3.get("debate_2_checked_and_nasal_codas", {}).get("per_source", {})
        for sid, val in d2_src.items():
            gp = val.get("grouped_pcts", {})
            gc = val.get("grouped_counts", {})
            d2_rows.append({
                "source_id": sid,
                "label": inv_src.get(sid, {}).get("label", sid),
                "year": val.get("year", 0),
                "total_tokens": val.get("total_tokens", 0),
                "bilabial_stop_pct": gp.get("bilabial_stop_pct", 0.0),
                "alveolar_stop_pct": gp.get("alveolar_stop_pct", 0.0),
                "velar_stop_pct": gp.get("velar_stop_pct", 0.0),
                "explicit_glottal_h_pct": gp.get("explicit_glottal_h_pct", 0.0),
                "total_explicit_checked_pct": gp.get("total_explicit_checked_pct", 0.0),
                "nasal_m_pct": gp.get("nasal_m_pct", 0.0),
                "nasal_n_pct": gp.get("nasal_n_pct", 0.0),
                "nasal_ng_pct": gp.get("nasal_ng_pct", 0.0),
                "total_nasal_coda_pct": gp.get("total_nasal_coda_pct", 0.0),
                "open_pct": gp.get("open_pct", 0.0),
                "checked_count": gc.get("total_explicit_checked", 0),
                "nasal_count": gc.get("total_nasal_coda", 0),
                "is_duplicate_witness": sid == "01_DHS_v2_ink_qa",
            })
        d2_rows.sort(key=lambda r: (r["year"], r["source_id"]))

        # Audit 04: Syntax timeline (乞 / 共 / 阮 / 恁 / 伊)
        syntax_rows: List[Dict[str, Any]] = []
        for b in a4.get("frequency_tables_by_book", []):
            d1 = b.get("domain1_passive_causative_dative", {})
            d2 = b.get("domain2_disposal_comitative", {})
            d3 = b.get("domain3_pronouns_plurality", {})
            syntax_rows.append({
                "book_id": b.get("book_id", ""),
                "title": b.get("title", ""),
                "year": b.get("year", 0),
                "year_display": b.get("year_display", ""),
                "register_zh": b.get("register_zh", ""),
                "clean_cjk_chars": b.get("clean_cjk_chars", 0),
                "romanized_units": b.get("romanized_units", 0),
                "khit_vernacular": int(d1.get("khit_grammatical_vernacular_sum", 0)) + int(d1.get("rom_kit_tokens", 0)),
                "khit_hanzi": int(d1.get("khit_grammatical_vernacular_sum", 0)),
                "khit_rom": int(d1.get("rom_kit_tokens", 0)),
                "kong_vernacular": int(d2.get("kong_grammatical_vernacular_sum", 0)) + int(d2.get("rom_cang_tokens", 0)),
                "kong_hanzi": int(d2.get("kong_grammatical_vernacular_sum", 0)),
                "kong_rom": int(d2.get("rom_cang_tokens", 0)),
                "ruan_goan": int(d3.get("hanzi_goan_ruan", 0)) + int(d3.get("rom_goan_guan", 0)),
                "nen_lin": int(d3.get("hanzi_lin_nen", 0)) + int(d3.get("rom_lun_lin", 0)),
                "yi_i": int(d3.get("hanzi_i_yi_pronoun", 0)) + int(d3.get("rom_i_y_e", 0)),
            })
        syntax_rows.sort(key=lambda r: (r["year"], r["book_id"]))

        # Corpus composition (18 books + 8 canonical sections)
        comp_books = [
            {
                "book_id": b["book_id"],
                "title": b["title"],
                "year": b["year"],
                "year_display": b["year_display"],
                "language_scope": b["language_scope"],
                "pages_indexed": b["pages_indexed"],
                "records_indexed": b["records_indexed"],
                "overlaid_records": b["overlaid_records"],
            }
            for b in self.manifest.get("books", [])
        ]
        comp_books.sort(key=lambda r: (-r["records_indexed"], r["year"]))

        # 4 Empirical Audits metadata
        a1_tot = a1.get("corpus_inventory", {}).get("grand_totals", {})
        a3_tot = a3.get("corpus_inventory", {}).get("totals_unique_works_excl_dhs_v2_duplicate_witness", {})
        a4_tot = a4.get("corpus_totals", {})
        empirical_audits = [
            {
                "id": "AUDIT_01",
                "title": "马尼拉早期汉文木刻三部曲实证核查 (van der Loon 1966/67 复核)",
                "file_md": "docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.md",
                "file_json": "docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.json",
                "metrics": {
                    "physical_pages": a1_tot.get("physical_pages", 1400),
                    "clean_cjk_chars": a1_tot.get("clean_cjk_chars", 209808),
                    "confirmed_claims": len(a1.get("confirmed_claims", [])),
                    "new_attestations": len(a1.get("new_attestations", [])),
                    "refinements": len(a1.get("refinements_and_corrections", [])),
                },
                "summary": "全量核验 1593《实录》、1606《正教便览》、1607《格物穷理便览》1,400 页木刻版式与天主译名演变矩阵。",
            },
            {
                "id": "AUDIT_02",
                "title": "漳州话语法传抄谱系与 Klöter (2011) 实证对勘",
                "file_md": "docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.md",
                "file_json": "docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.json",
                "metrics": {
                    "ub1027_examples": a2.get("corpus_metrics", {}).get("02_UB_Ms1027", {}).get("total_hokkien_examples", 1284),
                    "bayer_examples": a2.get("corpus_metrics", {}).get("ext_B08_Bayer1730_v1", {}).get("chin_cheu_total_romanization_examples", 330),
                    "parallel_collations": len(a2.get("parallel_example_collation_36", [])),
                },
                "summary": "系统比对 1620 UB Ms.1027、1716 AUST Tomo 211 与 1730 Bayer《中华博物馆》，量化追踪 36 组平行语法例句与传抄讹变。",
            },
            {
                "id": "AUDIT_03",
                "title": "1604–1838 早期闽南语历史音韵量化实证审计",
                "file_md": "docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.md",
                "file_json": "docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.json",
                "metrics": {
                    "unique_works": a3_tot.get("sources_count", 9),
                    "entries": a3_tot.get("entries", 28867),
                    "clean_hokkien_tokens": a3_tot.get("clean_hokkien_syllable_tokens", 63085),
                },
                "summary": "横跨 234 年、63,085 个洁净音节，量化检验浊塞/鼻音声母（b/m, l/n, g/ng）、入声韵尾（-p/-t/-k/-h）、齿龈音与声调系统。",
            },
            {
                "id": "AUDIT_04",
                "title": "1592–1838 早期闽南语虚词与历史句法实证库 (Chappell & Peyraube / 连金发验证)",
                "file_md": "docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.md",
                "file_json": "docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.json",
                "metrics": {
                    "books_analyzed": a4_tot.get("books_analyzed", 14),
                    "clean_cjk_chars": a4_tot.get("clean_cjk_chars", 275572),
                    "verified_concordances": a4_tot.get("total_verified_concordances", 385),
                },
                "summary": "经句法消歧统计 14 书（含 HAB 14 册）的被动/使役「乞」、处置/伴随「共」、代词「阮/恁/伊」与 385 条逐字核验例句。",
            },
        ]

        # 4 Thematic Databases metadata
        db2 = self._read_json(self.thematic_dir / "DB_02_MANILA_TRILOGY_SOUND_MATRIX.json")
        db4 = self._read_json(self.thematic_dir / "DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.json")
        db1_count = self._count_jsonl_lines(self.thematic_dir / "DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.jsonl")
        db3_count = self._count_jsonl_lines(self.thematic_dir / "DB_03_MANDARIN_VS_HOKKIEN_1593_1730.jsonl")
        db2_stats = db2.get("summary_statistics", {})
        db4_stats = db4.get("summary_counts", {})

        thematic_databases = [
            {
                "id": "DB_01",
                "title": "1592–1838 早期闽南语历时大辞典数据库",
                "files": [
                    "docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.jsonl",
                    "docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.csv",
                    "docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.xlsx",
                ],
                "primary_count": db1_count,
                "primary_unit": "历时词条",
                "summary": "跨 246 年闽南语汉字、早期罗马字、西/英释义与声调历时对照大词表，提供 JSONL / CSV / Excel 多格式。",
            },
            {
                "id": "DB_02",
                "title": "马尼拉汉文木刻三部曲闽南语音译字声韵矩阵库",
                "files": [
                    "docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.json",
                    "docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.csv",
                ],
                "primary_count": db2_stats.get("total_phonetic_clusters", 290),
                "primary_unit": "音译词簇",
                "extra_metrics": {
                    "variants": db2_stats.get("total_distinct_orthographic_variants", 553),
                    "occurrences": db2_stats.get("total_attested_occurrences", 6009),
                    "syllable_pairs": db2_stats.get("total_syllable_alignment_pairs", 1076),
                    "clusters_by_category": db2_stats.get("clusters_by_category", {}),
                },
                "summary": "覆盖 290 组拉丁/西语宗教与地理专名闽南语音译簇、553 种异写变体与 6,009 次原书实证出现。",
            },
            {
                "id": "DB_03",
                "title": "1593–1730 早期官话 vs 闽南语跨方言对照数据库",
                "files": [
                    "docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.jsonl",
                    "docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.csv",
                ],
                "primary_count": db3_count,
                "primary_unit": "跨方言对照项",
                "summary": "对齐 DHS 官话/闽南语双栏、Díaz 1643 莱顿/柏林官话辞典与 Varo 1703 官话语法的跨方言音义对照库。",
            },
            {
                "id": "DB_04",
                "title": "16–17 世纪马尼拉唐人海洋贸易、民俗与医药专题库",
                "files": [
                    "docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.json",
                    "docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.md",
                ],
                "primary_count": db4_stats.get("total_records", 2051),
                "primary_unit": "社会史实证记录",
                "extra_metrics": {
                    "by_theme": db4_stats.get("by_theme", {}),
                },
                "summary": "深度挖掘 HAB 14 册菲律宾唐人手稿及 DHS/三部曲中的账册贸易（1,497）、民俗信仰（88）、族群社会（409）与本草医药（57）。",
            },
        ]

        return {
            "voiced_stops_nasals": d1_rows,
            "checked_and_nasal_codas": d2_rows,
            "phonology_totals": a3_tot,
            "syntax_timeline": syntax_rows,
            "syntax_concordances_by_domain": a4_tot.get("concordances_by_domain", {}),
            "corpus_composition": {
                "books": comp_books,
                "canonical_sections": self.manifest.get("canonical_section_counts", {}),
            },
            "empirical_audits": empirical_audits,
            "thematic_databases": thematic_databases,
        }

    def _count_jsonl_lines(self, path: Path) -> int:
        if not path.is_file():
            return 0
        with path.open("r", encoding="utf-8") as fh:
            return sum(1 for ln in fh if ln.strip())

    def search(
        self,
        q: str = "",
        mode: str = "all",
        source: str = "",
        section: str = "",
        overlay_only: bool = False,
        year_min: Optional[int] = None,
        year_max: Optional[int] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> Dict[str, Any]:
        t0 = time.perf_counter()
        q_clean = (q or "").strip()
        mode_norm = (mode or "all").strip().lower()
        if mode_norm not in {"all", "hanzi", "rom", "western"}:
            mode_norm = "all"
        limit = max(1, min(int(limit), 200))
        offset = max(0, int(offset))

        clauses: List[str] = []
        params: List[Any] = []

        if source:
            src_low = source.strip().lower()
            mapped = self.book_alias_map.get(src_low)
            if mapped:
                clauses.append("(book_id = ? OR source_id = ?)")
                params.extend([mapped, mapped])
            else:
                like_src = f"%{src_low}%"
                clauses.append("(LOWER(book_id) LIKE ? OR LOWER(source_id) LIKE ?)")
                params.extend([like_src, like_src])

        if section:
            sec_norm = cs.normalize_section_filter(section)
            if sec_norm:
                clauses.append("canonical_section = ?")
                params.append(sec_norm)

        if overlay_only:
            clauses.append("overlay_status != 'raw'")

        if year_min is not None:
            clauses.append("year >= ?")
            params.append(int(year_min))
        if year_max is not None:
            clauses.append("year <= ?")
            params.append(int(year_max))

        if q_clean:
            q_hanzi = fold_hanzi(q_clean)
            q_latin = cs.normalize_latin(q_clean)
            if mode_norm == "hanzi":
                like_h = f"%{q_hanzi}%"
                clauses.append("(hanzi_folded LIKE ? OR overlay_folded LIKE ?)")
                params.extend([like_h, like_h])
            elif mode_norm == "rom":
                like_r = f"%{q_latin}%"
                clauses.append("(rom_norm LIKE ? OR overlay_norm LIKE ?)")
                params.extend([like_r, like_r])
            elif mode_norm == "western":
                like_w = f"%{q_latin}%"
                like_zh = f"%{q_hanzi}%"
                clauses.append(
                    "(gloss_norm LIKE ? OR expanded_norm LIKE ? OR overlay_norm LIKE ? OR zh_gloss_folded LIKE ?)"
                )
                params.extend([like_w, like_w, like_w, like_zh])
            else:
                # mode == "all": 3-way + derived plain-Chinese gloss + overlay
                like_h = f"%{q_hanzi}%"
                like_l = f"%{q_latin}%"
                clauses.append(
                    "(hanzi_folded LIKE ? OR rom_norm LIKE ? OR gloss_norm LIKE ? "
                    "OR expanded_norm LIKE ? OR zh_gloss_folded LIKE ? "
                    "OR overlay_folded LIKE ? OR overlay_norm LIKE ?)"
                )
                params.extend([like_h, like_l, like_l, like_l, like_h, like_h, like_l])

        where_sql = (" WHERE " + " AND ".join(clauses)) if clauses else ""

        # Priority ordering: exact matches first, then overlaid records, then chronological
        order_clauses: List[str] = []
        order_params: List[Any] = []
        if q_clean:
            q_hanzi = fold_hanzi(q_clean)
            q_latin = cs.normalize_latin(q_clean)
            order_clauses.append(
                "CASE WHEN hanzi_folded = ? OR rom_norm = ? OR gloss_norm = ? THEN 0 "
                "WHEN overlay_status != 'raw' THEN 1 ELSE 2 END"
            )
            order_params.extend([q_hanzi, q_latin, q_latin])
        order_clauses.extend(["year ASC", "id ASC"])
        order_sql = " ORDER BY " + ", ".join(order_clauses)

        count_sql = f"SELECT COUNT(*) AS cnt FROM records{where_sql}"
        data_sql = f"SELECT * FROM records{where_sql}{order_sql} LIMIT ? OFFSET ?"

        if self.in_memory:
            with self._mem_lock:
                conn = self._open_db()
                total_matches = int(conn.execute(count_sql, params).fetchone()["cnt"])
                rows = conn.execute(data_sql, params + order_params + [limit, offset]).fetchall()
        else:
            conn = self._open_db()
            try:
                total_matches = int(conn.execute(count_sql, params).fetchone()["cnt"])
                rows = conn.execute(data_sql, params + order_params + [limit, offset]).fetchall()
            finally:
                conn.close()

        results: List[Dict[str, Any]] = []
        for row in rows:
            src_id = row["source_id"]
            page_num = int(row["pdf_page"])
            tile_ok = self.has_tile(src_id, page_num)
            patch_id = row["overlay_patch_id"]
            patch_meta = self.overlay_by_id.get(patch_id, {}) if patch_id else {}
            tc_raw = row["tone_category_json"]
            td_raw = row["tone_mark_decoded_json"]
            rec_dict: Dict[str, Any] = {
                "record_id": row["record_id"],
                "book_id": row["book_id"],
                "book_title": row["book_title"],
                "year": int(row["year"]),
                "year_display": row["year_display"],
                "source_id": src_id,
                "pdf_page": page_num,
                "folio_label": row["folio_label"],
                "canonical_section": row["canonical_section"],
                "raw_section_type": row["raw_section_type"],
                "entry_ref": row["entry_ref"],
                "hanzi": row["hanzi"],
                "romanization": row["romanization"],
                "gloss": row["gloss"],
                "diplomatic_line": row["diplomatic_line"],
                "overlay_text": row["overlay_text"],
                "overlay_status": row["overlay_status"],
                "overlay_patch_id": patch_id,
                "overlay_field": patch_meta.get("field"),
                "overlay_old_text": patch_meta.get("old_text"),
                "overlay_new_text": patch_meta.get("new_text"),
                "overlay_reason": patch_meta.get("reason"),
                "overlay_loop": patch_meta.get("loop"),
                "zh_gloss_plain": row["zh_gloss_plain"],
                "expanded_western": row["expanded_western"],
                "gloss_confidence": row["gloss_confidence"],
                "gloss_provenance": row["gloss_provenance"],
                "lexical_hints_unreviewed": row["lexical_hints_unreviewed"] or None,
                "candidate_translation": row["candidate_translation"] or None,
                "translation_tier": row["translation_tier"] or None,
                "verification_status": row["verification_status"] or None,
                "dhs_m4_status": row["dhs_m4_status"],
                "tone_category": json.loads(tc_raw) if tc_raw else None,
                "tone_mark_decoded": json.loads(td_raw) if td_raw else None,
                "has_tile": tile_ok,
                "tile_url": (
                    f"/api/tile?source={urllib.parse.quote(src_id)}&page={page_num}"
                    if tile_ok
                    else None
                ),
            }
            chicago, bibtex = _make_citations(rec_dict)
            rec_dict["citation_chicago"] = chicago
            rec_dict["citation_bibtex"] = bibtex
            results.append(rec_dict)

        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return {
            "query": {
                "q": q_clean,
                "mode": mode_norm,
                "source": source or None,
                "section": section or None,
                "overlay_only": overlay_only,
                "year_min": year_min,
                "year_max": year_max,
            },
            "total_matches": total_matches,
            "returned": len(results),
            "limit": limit,
            "offset": offset,
            "elapsed_ms": elapsed_ms,
            "results": results,
        }

    def list_overlays(
        self,
        verdict: str = "",
        loop: str = "",
        source: str = "",
        q: str = "",
        limit: int = 339,
        offset: int = 0,
    ) -> Dict[str, Any]:
        verdict_u = (verdict or "").strip().upper()
        loop_u = (loop or "").strip().upper()
        src_l = (source or "").strip().lower()
        q_l = (q or "").strip().lower()
        q_h = fold_hanzi(q or "")
        limit = max(1, min(int(limit), 1000))
        offset = max(0, int(offset))

        matched: List[Dict[str, Any]] = []
        by_status = Counter()
        by_loop = Counter()
        by_source = Counter()

        for p in self.overlays_raw:
            st = str(p.get("status") or "").upper()
            lp = str(p.get("loop") or "").upper()
            sid = str(p.get("source_id") or "")
            by_status[st] += 1
            by_loop[lp] += 1
            by_source[sid] += 1

            if verdict_u and st != verdict_u:
                continue
            if loop_u and lp != loop_u:
                continue
            if src_l and src_l not in sid.lower():
                continue
            if q_l:
                blob = " ".join(
                    str(p.get(k) or "")
                    for k in ("patch_id", "source_id", "field", "old_text", "new_text", "reason", "loop")
                )
                if q_l not in blob.lower() and (not q_h or q_h not in fold_hanzi(blob)):
                    continue

            page_num = p.get("pdf_page")
            tile_ok = self.has_tile(sid, page_num)
            item = dict(p)
            item["has_tile"] = tile_ok
            item["tile_url"] = (
                f"/api/tile?source={urllib.parse.quote(sid)}&page={int(page_num)}"
                if tile_ok and page_num is not None
                else None
            )
            matched.append(item)

        page_slice = matched[offset : offset + limit]
        return {
            "total_overlays": len(self.overlays_raw),
            "filtered_matches": len(matched),
            "returned": len(page_slice),
            "limit": limit,
            "offset": offset,
            "facets": {
                "by_status": dict(by_status),
                "by_loop": dict(by_loop),
                "by_source": dict(sorted(by_source.items())),
            },
            "overlays": page_slice,
        }


class WorkbenchHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(
        self,
        server_address: Tuple[str, int],
        backend: CorpusWorkbenchBackend,
        ui_index_path: Path = UI_INDEX_PATH,
    ) -> None:
        self.backend = backend
        self.ui_index_path = ui_index_path
        super().__init__(server_address, WorkbenchRequestHandler)


class WorkbenchRequestHandler(BaseHTTPRequestHandler):
    server: WorkbenchHTTPServer  # type: ignore[assignment]

    def log_message(self, format: str, *args: Any) -> None:
        # Keep console output clean unless verbose requested
        if getattr(self.server, "verbose", False):
            super().log_message(format, *args)

    def _send_json(self, payload: Any, status: int = HTTPStatus.OK) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def _send_html(self, path: Path) -> None:
        if not path.is_file():
            self._send_json({"error": "ui_not_found", "message": "index.html missing"}, HTTPStatus.NOT_FOUND)
            return
        raw = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def _send_png(self, path: Path) -> None:
        raw = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "image/png")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "public, max-age=3600")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def _parse_int(self, val: Optional[str], default: Optional[int] = None) -> Optional[int]:
        if val is None or val == "":
            return default
        try:
            return int(val)
        except ValueError:
            return default

    def do_GET(self) -> None:  # noqa: N802
        parsed = urllib.parse.urlsplit(self.path)
        route = parsed.path
        qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=False)

        def first(key: str, default: str = "") -> str:
            vals = qs.get(key)
            return vals[0] if vals else default

        if route in ("/", "/index.html"):
            self._send_html(self.server.ui_index_path)
            return

        if route == "/api/overview":
            self._send_json(self.server.backend.overview_payload)
            return

        if route == "/api/books":
            self._send_json(self.server.backend.books_payload)
            return

        if route == "/api/analytics":
            self._send_json(self.server.backend.analytics_payload)
            return

        if route == "/api/overlays":
            verdict = first("verdict") or first("status")
            loop = first("loop")
            source = first("source")
            q = first("q")
            limit = self._parse_int(first("limit"), 339) or 339
            offset = self._parse_int(first("offset"), 0) or 0
            payload = self.server.backend.list_overlays(
                verdict=verdict,
                loop=loop,
                source=source,
                q=q,
                limit=limit,
                offset=offset,
            )
            self._send_json(payload)
            return

        if route == "/api/search":
            q = first("q")
            mode = first("mode", "all")
            source = first("source")
            section = first("section")
            ov_raw = first("overlay_only", "0").strip().lower()
            overlay_only = ov_raw in ("1", "true", "yes")
            year_min = self._parse_int(first("year_min"), None)
            year_max = self._parse_int(first("year_max"), None)
            limit = self._parse_int(first("limit"), 50)
            offset = self._parse_int(first("offset"), 0)
            if limit is None:
                limit = 50
            if offset is None:
                offset = 0
            try:
                payload = self.server.backend.search(
                    q=q,
                    mode=mode,
                    source=source,
                    section=section,
                    overlay_only=overlay_only,
                    year_min=year_min,
                    year_max=year_max,
                    limit=limit,
                    offset=offset,
                )
            except ValueError as exc:
                self._send_json({"error": "invalid_query", "message": str(exc)}, HTTPStatus.BAD_REQUEST)
                return
            self._send_json(payload)
            return

        if route == "/api/tile":
            source = first("source")
            page_str = first("page")
            if not source or ".." in source or "/" in source or "\\" in source or not SAFE_SOURCE_RE.match(source):
                self._send_json(
                    {"error": "invalid_source", "message": "Invalid or disallowed source identifier."},
                    HTTPStatus.BAD_REQUEST,
                )
                return
            if not page_str or not SAFE_PAGE_RE.match(page_str):
                self._send_json(
                    {"error": "invalid_page", "message": "Page must be a positive integer (1-9999)."},
                    HTTPStatus.BAD_REQUEST,
                )
                return
            page_num = int(page_str)
            tile_path, err = resolve_tile_path(source, page_num, tiles_root=self.server.backend.tiles_dir)
            if err in ("invalid_source", "invalid_page"):
                self._send_json(
                    {"error": err, "message": "Invalid source or page parameter."},
                    HTTPStatus.BAD_REQUEST,
                )
                return
            if tile_path is None:
                self._send_json(
                    {
                        "error": "tile_not_found",
                        "source": source,
                        "page": page_num,
                        "message": "Local high-res page tile is not present on this machine.",
                    },
                    HTTPStatus.NOT_FOUND,
                )
                return
            self._send_png(tile_path)
            return

        self._send_json({"error": "not_found", "path": route}, HTTPStatus.NOT_FOUND)


def create_server(
    host: str = "127.0.0.1",
    port: int = 8765,
    repo_root: Path = REPO_ROOT,
    cache_dir: Optional[Path] = None,
    in_memory: bool = False,
    tiles_dir: Optional[Path] = None,
    verbose: bool = False,
) -> WorkbenchHTTPServer:
    """Create a configured loopback-only WorkbenchHTTPServer instance."""
    if host not in ALLOWED_LOOPBACK_HOSTS:
        raise ValueError(
            f"Refusing to bind non-loopback host '{host}'. Allowed loopback hosts: {sorted(ALLOWED_LOOPBACK_HOSTS)}"
        )
    backend = CorpusWorkbenchBackend(
        repo_root=repo_root,
        cache_dir=cache_dir,
        in_memory=in_memory,
        tiles_dir=tiles_dir,
    )
    httpd = WorkbenchHTTPServer((host, port), backend=backend)
    httpd.verbose = verbose  # type: ignore[attr-defined]
    return httpd


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Local Offline Research Web Workbench Server (1592-1838 Early Hokkien Corpus)."
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Loopback bind host (strictly 127.0.0.1 / localhost / ::1). Default: 127.0.0.1",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8765,
        help="TCP port to listen on (0 = ephemeral). Default: 8765",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not automatically launch the default web browser on startup.",
    )
    parser.add_argument(
        "--in-memory",
        action="store_true",
        help="Build SQLite search index purely in memory instead of system temp dir.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print per-request HTTP access logs.",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    t0 = time.perf_counter()
    httpd = create_server(
        host=args.host,
        port=args.port,
        in_memory=args.in_memory,
        verbose=args.verbose,
    )
    actual_host, actual_port = httpd.server_address[:2]
    url = f"http://{actual_host}:{actual_port}/"
    ov = httpd.backend.overview_payload
    print(
        f"[Workbench] Ready in {time.perf_counter() - t0:.2f}s at {url}\n"
        f"[Workbench] Indexed {ov['book_count']} books, {ov['total_pages_indexed']} pages, "
        f"{ov['total_records_indexed']} records, {ov['overlay_patch_count']} Wave 8 overlays "
        f"(cache: {'in-memory' if args.in_memory else httpd.backend.db_path})"
    )
    if not args.no_browser:
        threading.Timer(0.4, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[Workbench] Shutting down cleanly.")
    finally:
        httpd.server_close()
        httpd.backend.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

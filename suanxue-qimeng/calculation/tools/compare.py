# -*- coding: utf-8 -*-
"""Two readings of the same pages, compared column by column.   Claude Opus 5.6 at effort max, 28 December 2026
  python313 -X utf8 tools/compare.py FOLDER_1 FOLDER_2 OUT        writes OUT.tsv (page, column, place, reading 1, reading 2, class) and OUT_NN.png, sheets with every difference cut out of the page
A difference of two forms of the same character (table FORMS) has the class f; everything else c. {..} and ( / ) are compared as well."""
import sys, re, difflib, unicodedata, collections; from pathlib import Path
R = Path(__file__).resolve().parent.parent
FORMS = '筭算 爲為 㪷斗 弟第 畒畝 畆畝 畞畝 畮畝 濶闊 闊濶 囬回 囘回 卽即 旣既 啟啓 荅答 圎圓 圖啚 䊮粲 麄麤 麤粗 衆眾 併并 幷并 裏裡 减減 冲沖 决決 凖準 况況 甞嘗 㝎定 徃往 逺遠 隂陰 陽阳 髙高 㣲微 徴徵 潄漱 値值 眞真 竒奇 恊協 尅剋 鉄鐵 銕鐵 錐䥖 槩概 㮣概 牀床 厯歷 歴歷 曆歷 晷㫷 冪羃 羃冪 幕冪 茍苟 艸草 叅參 㕘參 参參 收収 収收 効效 叚段 段叚 畧略 畱留 噐器 㸃點 點点 凢凡 兎兔 吴吳 呉吳 黄黃 横橫 録錄 緑綠 剰剩 乗乘 塼磚 甎磚 秪祗 秖祇 毎每 壻婿 强強 彊強 飱餐 飡餐 糧粮 粮糧 糓穀 榖穀 斈學 學学 鷄雞 雞鷄 觧解 觮解 數数 䥴鐫 耗秏 秏耗 箇個 个箇 塲場 塩鹽 鹽塩 寳寶 寶寳 珎珍 皷鼓 鼔鼓 簡蕑 牎窗 窻窗 靣面 歩步 步歩 虚虛 虗虛 尙尚 兊兌 兑兌 說説 税稅 悦悅 鋭銳 閲閱 脱脫 蛻蜕 産產 彦彥 顔顏 頼賴 贑贛 髪髮 抜拔 羣群 潛潜 潜潛 濳潛 青靑 靑青 清淸 淸清 晴晴 情情 吕呂 宫宮 禄祿 縁緣 綠緑 祿禄 録録 謡謠 遥遙 揺搖 摇搖 瑤瑶 曽曾 増增 贈赠 僧僧 層层 盖蓋 葢蓋 鈎鉤 勾句 句勾 絶絕 絕绝 刧劫 却卻 卻却 脚腳 腳脚 郷鄉 鄊鄉 卿鄕 鄕鄉 卧臥 臥卧 爾尔 尒爾 弥彌 珍珎 参叅 惣總 緫總 捴總 摠總 總総 総總 揔總 匀勻 均均 銭錢 賎賤 浅淺 残殘 践踐 線綫 綫線 㳂沿 沿沿 舩船 船舩 鈆鉛 絲丝 糸絲 䋲繩 縄繩 蝇蠅 鼡鼠 䑓臺 台臺 臺台 㙜臺 䕃蔭 蘓蘇 甦蘇 廵巡 迴回 逈迥 㝷尋 㝡最 冣最 㓛功 剏創 剙創 刱創 勲勳 匃丐 厨廚 廰廳 㕔廳 廪廩 庒莊 荘莊 圡土 坵丘 邱丘 坿附 㘴坐 埧壩 堦階 㙮塔 墻牆 牆墙 売賣 夀壽 寿壽 奬獎 孃娘 冨富 富冨 寛寬 尅克 屛屏 嵗歲 歳歲 島㠀 帋紙 㡳底 㡯庶 㢲巽 弔吊 弦絃 从從 従從 徳德 徧遍 恒恆 悪惡 愽博 愼慎 懐懷 擕攜 携攜 攷考 敎教 斉齊 㫁斷 断斷 於于 于於 昻昂 暦歷 曽曾 朢望 枏楠 栁柳 棋碁 椉乘 桼漆 㯃漆 楊杨 樑梁 檢撿 撿檢 栿桴 歿殁 每毎 氷冰 汙污 沉沈 泝溯 泪淚 況况 滿満 満滿 㵎澗 㶚灞 炉爐 無无 无無 煙烟 熈熙 犁犂 狥徇 猪豬 猫貓 玅妙 珤寶 甎磚 疎疏 疏疎 皃貌 皷鼓 盌碗 睂眉 矦侯 砲炮 碁棋 禀稟 秊年 秋秌 稜棱 稾稿 稿稾 穉稚 穐秋 窓窗 窰窯 竝並 並并 並竝 笋筍 筯箸 箒帚 篛箬 粧妝 糉粽 紬綢 絹縜 綉繡 緜綿 纎纖 罸罰 羗羌 翦剪 耴取 聨聯 聴聽 肎肯 胷胸 膓腸 舖鋪 舘館 艢檣 芲花 葉叶 蔾藜 虵蛇 蚤早 蝨虱 衂衄 衞衛 袟帙 裵裴 覇霸 覔覓 覊羈 觔斤 詠咏 誌志 諌諫 譌訛 讃讚 貟員 賔賓 賫齎 賷齎 贒賢 跡迹 蹟迹 踈疏 軆體 躰體 体體 輙輒 輭軟 辞辭 辭辤 辤辭 迯逃 逬迸 遊游 避避 邉邊 邊辺 郍那 醻酬 醤醬 釡釜 鈔抄 鉢缽 銜衔 鋪舖 鍫鍬 鎻鎖 鏁鎖 鎭鎮 鑒鑑 鑑鑒 閒間 間閒 閙鬧 関關 闗關 陜陝 険險 隣鄰 鄰隣 隷隸 雑雜 襍雜 離离 霊靈 頥頤 顋腮 飜翻 餘余 余餘 餽饋 駡罵 騐驗 験驗 驅駈 駈驅 骵體 髣彷 鬬鬭 鬪鬭 魏魏 魯鲁 鴈雁 鵞鵝 麪麵 麫麵 麯麴 黒黑 默黙 鼈鱉 齎賫 齒歯 龜亀 龝秋 兠兜 冐冒 凾函 刦劫 匳奩 毁毀 毀毁 搃總 兩両 両兩 錠定 鈞勻 徹撤 桒桑 叶協 壹一 㑹會 會会 㩁榷 㩀據 據据 拠據'.split()
F = {}
for w in FORMS:
    if len(w) == 2 and w[0] != w[1]: F.setdefault(w[0], w[0]); F.setdefault(w[1], w[1]); a, b = F[w[0]], F[w[1]]; F = {k: (b if v == a else v) for k, v in F.items()}
same = lambda a, b: len(a) == len(b) and all(x == y or F.get(x, x) == F.get(y, y) for x, y in zip(a, b))


def load(folder):
    P = {}
    for f in sorted((R / 'read' / folder).glob('*.txt')):
        t = f.read_text('utf-8').replace('\r', '')
        for m in re.finditer(r'=====PAGE (\w+)=====\n(.*?)(?====== *PAGE|\Z)', t, re.S):
            b = m[2].split('=====NOTES=====')[0].replace('=====END=====', ''); L = [x.rstrip() for x in b.strip('\n').split('\n')]
            P[m[1]] = ([unicodedata.normalize('NFC', x) for x in L if x.strip() and not x.startswith('F:')], [x for x in L if x.startswith('F:')], (re.search(r'=====NOTES=====\n(.*?)=====END', m[2], re.S) or ['', ''])[1].strip())
    return P


def cells(s):
    """the place of every sign of a line, measured in cells of a big character: small notes take half"""
    out, y, i = [], 0.0, 0
    while i < len(s):
        if s[i] == '{':
            e = s.find('}', i); e = len(s) - 1 if e < 0 else e; n = s[i:e + 1].count(';') + 1
            for k in range(i, e + 1): out.append(y)
            y += .75 * n; i = e + 1
        elif s[i] == '(':
            e = s.find(')', i); e = len(s) - 1 if e < 0 else e; a = s[i + 1:e].split('/'); h = max(len(re.sub(r'\{[^{}]*\}', '##', x)) for x in a) * .62; out.append(y); k = 0
            for part in a:
                z = 0
                for c in part: out.append(y + z); z += .62
                out.append(y + h)
            y += h; i = e + 1
        else: out.append(y); y += 1; i += 1
    return out + [y]


if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont; import numpy as np
    a, b, out = sys.argv[1:4]; A, B = load(a), load(b); rows = []; print(a, len(A), 'pages |', b, len(B), 'pages | in both', len(set(A) & set(B)))
    for p in sorted(set(A) & set(B)):
        la, lb = A[p][0], B[p][0]
        if len(la) != 10 or len(lb) != 10: print('  ', p, 'columns', len(la), len(lb))
        for c in range(max(len(la), len(lb))):
            x, y = (la[c] if c < len(la) else ''), (lb[c] if c < len(lb) else ''); pa = cells(x)
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
                if op != 'equal': rows.append([p, c + 1, round(pa[min(i1, len(pa) - 1)], 1), x[max(0, i1 - 3):i1], x[i1:i2], y[j1:j2], x[i2:i2 + 3], 'f' if same(x[i1:i2], y[j1:j2]) else 's' if not re.sub(r'[()/　]', '', x[i1:i2] + y[j1:j2]) else 'c'])
    (R / 'compare').mkdir(exist_ok=True); (R / 'compare' / (out + '.tsv')).write_text('page\tcolumn\tcell\tbefore\treading 1\treading 2\tafter\tclass\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows), encoding='utf-8', newline='\n')
    n = collections.Counter(r[-1] for r in rows); tot = sum(len(re.sub(r'[()/　{};-]', '', ''.join(v[0]))) for k, v in A.items() if k in B); print('characters', tot, '| differences', dict(n))

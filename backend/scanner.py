import os
import re
import random
from pathlib import Path

VIDEO_EXTENSIONS = {'.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.rmvb', '.rm', '.webm', '.m4v'}

RELEASE_GROUP_PATTERNS = [
    r'\[.*?\]',
    r'\(.*?\)',
    r'【.*?】',
    r'「.*?」',
]

QUALITY_TERMS = [
    '1080p', '720p', '2160p', '4k', '4K',
    'bdrip', 'brrip', 'bluray', 'blu-ray', 'web-dl', 'webrip', 'web',
    'hdtv', 'dvdrip', 'dvdscr', 'camrip', 'ts', 'telemaster',
    'x264', 'x265', 'h264', 'h265', 'h\.264', 'h\.265', 'hevc',
    'aac', 'ac3', 'dts', 'ddp', 'ddp5', 'ddp5\.1', 'truehd',
    '10bit', '8bit', 'hdr', 'sdr',
]

LANGUAGE_TERMS = [
    '国语', '粤语', '英语', '日语', '韩语', '法语', '德语',
    '中字', '中英', '双语', '字幕', '内嵌',
    'chinese', 'mandarin', 'cantonese', 'english', 'sub',
]

COMMON_NOISE = [
    '完整版', '未删减', '删减版', '导演剪辑', '加长版', '特别版',
    'remastered', 'repack', 'proper', 'limited', 'unrated',
    'final', 'internal', 'extended', 'imax',
]


def clean_filename(filename):
    name = Path(filename).stem

    for pattern in RELEASE_GROUP_PATTERNS:
        name = re.sub(pattern, ' ', name, flags=re.IGNORECASE)

    all_terms = QUALITY_TERMS + LANGUAGE_TERMS + COMMON_NOISE
    for term in all_terms:
        name = re.sub(r'\b' + re.escape(term) + r'\b', ' ', name, flags=re.IGNORECASE)

    name = re.sub(r'[._\-]+', ' ', name)

    name = re.sub(r'\s+', ' ', name).strip()

    return name


MOVIE_DATABASE = [
    {"code": "A001", "title": "肖申克的救赎", "en_title": "The Shawshank Redemption", "year": 1994, "genre": "剧情/犯罪", "director": "弗兰克·德拉邦特", "summary": "一场关于希望与自由的救赎。银行家安迪被陷害入狱，在肖申克监狱中，他用智慧和信念改变了自己和狱友的命运。"},
    {"code": "A002", "title": "教父", "en_title": "The Godfather", "year": 1972, "genre": "剧情/犯罪", "director": "弗朗西斯·福特·科波拉", "summary": "柯里昂家族的传奇故事。老教父维托遇刺后，小儿子迈克从战争英雄沦为新一代教父，开启了黑手党家族的新篇章。"},
    {"code": "A003", "title": "霸王别姬", "en_title": "Farewell My Concubine", "year": 1993, "genre": "剧情/爱情", "director": "陈凯歌", "summary": "段小楼与程蝶衣是一对师兄弟，他们从小一起学戏，共同演绎《霸王别姬》。半个世纪的风雨变迁中，两人的命运与京剧紧密相连。"},
    {"code": "B001", "title": "阿甘正传", "en_title": "Forrest Gump", "year": 1994, "genre": "剧情/爱情", "director": "罗伯特·泽米吉斯", "summary": "智商只有75的阿甘，凭借单纯的信念和善良的本性，意外参与了美国20世纪后半叶的几乎所有重大事件。"},
    {"code": "B002", "title": "泰坦尼克号", "en_title": "Titanic", "year": 1997, "genre": "剧情/爱情", "director": "詹姆斯·卡梅隆", "summary": "1912年，豪华邮轮泰坦尼克号在首航中撞上冰山沉没。船上的穷画家杰克与贵族少女罗丝，谱写了一段感人至深的爱情故事。"},
    {"code": "B003", "title": "美丽人生", "en_title": "Life is Beautiful", "year": 1997, "genre": "剧情/喜剧", "director": "罗伯托·贝尼尼", "summary": "二战期间，犹太裔父亲圭多为了保护儿子的纯真心灵，在纳粹集中营中编造了一个美丽的谎言——这一切只是一场游戏。"},
    {"code": "C001", "title": "这个杀手不太冷", "en_title": "Léon: The Professional", "year": 1994, "genre": "剧情/动作", "director": "吕克·贝松", "summary": "孤独的职业杀手莱昂，与邻居家的小女孩玛蒂尔达相遇。两人之间产生了一种超越亲情的羁绊，莱昂也因此走上了一条不归路。"},
    {"code": "C002", "title": "千与千寻", "en_title": "Spirited Away", "year": 2001, "genre": "动画/奇幻", "director": "宫崎骏", "summary": "10岁的少女千寻误入神灵世界，为了拯救变成猪的父母，她在汤屋里开始了奇幻的冒险之旅。"},
    {"code": "C003", "title": "盗梦空间", "en_title": "Inception", "year": 2010, "genre": "科幻/悬疑", "director": "克里斯托弗·诺兰", "summary": "道姆·柯布是一位专门盗取他人梦境中秘密的高手。一次，他接到了一个不可能的任务——植入一个想法，而非窃取。"},
    {"code": "D001", "title": "星际穿越", "en_title": "Interstellar", "year": 2014, "genre": "科幻/冒险", "director": "克里斯托弗·诺兰", "summary": "地球即将毁灭，一群勇敢的探险家穿越虫洞，为人类寻找新的家园。这是一场关于爱、时间与生存的史诗。"},
    {"code": "D002", "title": "无间道", "en_title": "Infernal Affairs", "year": 2002, "genre": "剧情/犯罪", "director": "刘伟强", "summary": "警方与黑帮互相安插卧底，两个身份错位的人，在无尽的谎言与猜疑中，拼命寻找真实的自己。"},
    {"code": "D003", "title": "海上钢琴师", "en_title": "The Legend of 1900", "year": 1998, "genre": "剧情/音乐", "director": "朱塞佩·托纳多雷", "summary": "1900是一个在船上出生、从未踏上陆地的天才钢琴师。他的一生都在那艘船上度过，用音乐讲述着自己的故事。"},
    {"code": "E001", "title": "辛德勒的名单", "en_title": "Schindler's List", "year": 1993, "genre": "剧情/历史", "director": "史蒂文·斯皮尔伯格", "summary": "二战期间，德国商人奥斯卡·辛德勒在波兰开设工厂，最终拯救了1100多名犹太人的生命。"},
    {"code": "E002", "title": "楚门的世界", "en_title": "The Truman Show", "year": 1998, "genre": "剧情/科幻", "director": "彼得·威尔", "summary": "楚门从出生起就活在一场真人秀中，他的一切都被亿万观众注视着。直到有一天，他开始怀疑自己的世界。"},
    {"code": "E003", "title": "让子弹飞", "en_title": "Let the Bullets Fly", "year": 2010, "genre": "剧情/喜剧", "director": "姜文", "summary": "民国年间，土匪张麻子冒充县长来到鹅城，与当地恶霸黄四郎展开了一场斗智斗勇的较量。"},
    {"code": "F001", "title": "蝙蝠侠：黑暗骑士", "en_title": "The Dark Knight", "year": 2008, "genre": "动作/犯罪", "director": "克里斯托弗·诺兰", "summary": "小丑降临哥谭市，蝙蝠侠面临前所未有的道德困境。秩序与混沌之间，他必须做出选择。"},
    {"code": "F002", "title": "忠犬八公的故事", "en_title": "Hachi: A Dog's Tale", "year": 2009, "genre": "剧情/家庭", "director": "拉斯·霍尔斯道姆", "summary": "小狗八公每天在车站等候主人归来，即使主人已经去世，它依然坚守了十年。"},
    {"code": "F003", "title": "狮子王", "en_title": "The Lion King", "year": 1994, "genre": "动画/冒险", "director": "罗杰·阿勒斯", "summary": "辛巴从一个天真的小狮子成长为草原之王的故事。这是一部关于成长、责任与救赎的经典动画。"},
]


def guess_title_from_filename(filename):
    original_name = Path(filename).stem

    for movie in MOVIE_DATABASE:
        code_upper = movie['code'].upper()
        if code_upper in original_name.upper():
            return movie

    match = re.search(r'[A-Z]\d{3}', original_name.upper())
    if match:
        for movie in MOVIE_DATABASE:
            if movie['code'].upper() == match.group():
                return movie

    cleaned_name = clean_filename(filename)
    cleaned_name_no_space = cleaned_name.lower().replace(' ', '')

    for movie in MOVIE_DATABASE:
        en_title_no_space = movie['en_title'].lower().replace(' ', '')
        if en_title_no_space in cleaned_name_no_space:
            return movie

        if movie['title'] in cleaned_name:
            return movie

        if movie['en_title'].lower() in cleaned_name.lower():
            return movie

    for movie in MOVIE_DATABASE:
        if movie['title'] in original_name:
            return movie
        if movie['en_title'].lower().replace(' ', '') in original_name.lower().replace(' ', ''):
            return movie

    return None


def scan_movie_folder(folder_path):
    movies = []
    if not os.path.exists(folder_path):
        return movies

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            ext = Path(file).suffix.lower()
            if ext in VIDEO_EXTENSIONS:
                full_path = os.path.join(root, file)
                info = guess_title_from_filename(file)
                if info:
                    movies.append({
                        "filename": file,
                        "filepath": full_path,
                        "code": info["code"],
                        "title": info["title"],
                        "en_title": info["en_title"],
                        "year": info["year"],
                        "summary": info["summary"],
                        "poster_url": f"/api/posters/proxy/{info['code']}"
                    })
                else:
                    code = re.search(r'[A-Z]\d{3}', file.upper())
                    code_str = code.group() if code else file
                    movies.append({
                        "filename": file,
                        "filepath": full_path,
                        "code": code_str,
                        "title": f"未知影片 ({code_str})",
                        "en_title": "Unknown",
                        "year": 0,
                        "summary": "无法识别此影片，请确认文件名是否正确。",
                        "poster_url": "/api/posters/proxy/default"
                    })
    return movies


def get_related_movies(code, max_results=5):
    target = None
    for movie in MOVIE_DATABASE:
        if movie['code'].upper() == code.upper():
            target = movie
            break

    if not target:
        return []

    related = []
    target_genres = set(target.get('genre', '').split('/'))
    target_director = target.get('director', '')

    for movie in MOVIE_DATABASE:
        if movie['code'].upper() == code.upper():
            continue

        score = 0
        movie_genres = set(movie.get('genre', '').split('/'))

        genre_overlap = target_genres & movie_genres
        if genre_overlap:
            score += len(genre_overlap) * 2

        if movie.get('director', '') == target_director:
            score += 3

        if abs(movie.get('year', 0) - target.get('year', 0)) <= 5:
            score += 1

        if score > 0:
            related.append({
                'code': movie['code'],
                'title': movie['title'],
                'en_title': movie.get('en_title', ''),
                'year': movie.get('year', 0),
                'genre': movie.get('genre', ''),
                'director': movie.get('director', ''),
                'summary': movie.get('summary', ''),
                'poster_url': f"/api/posters/proxy/{movie['code']}",
                'relation_score': score,
                'reasons': []
            })

            if genre_overlap:
                related[-1]['reasons'].append(f"同类型: {', '.join(genre_overlap)}")
            if movie.get('director', '') == target_director:
                related[-1]['reasons'].append(f"同导演: {target_director}")
            if abs(movie.get('year', 0) - target.get('year', 0)) <= 5:
                related[-1]['reasons'].append(f"年代相近: {movie.get('year', '')}")

    related.sort(key=lambda x: x['relation_score'], reverse=True)
    return related[:max_results]


def get_movie_by_code(code):
    for movie in MOVIE_DATABASE:
        if movie['code'].upper() == code.upper():
            return movie
    return None

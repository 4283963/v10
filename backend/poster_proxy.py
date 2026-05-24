import os
import hashlib
import urllib.request
import urllib.error
from pathlib import Path


POSTER_CACHE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posters')

EXTERNAL_POSTER_SOURCES = {
    "douban": "https://img9.doubanio.com/view/photo/m_ratio_poster/public/p{id}.jpg",
    "imdb": "https://image.tmdb.org/t/p/w500/{path}",
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
}


def ensure_cache_dir():
    os.makedirs(POSTER_CACHE_DIR, exist_ok=True)


def get_cached_poster_path(code):
    ensure_cache_dir()
    return os.path.join(POSTER_CACHE_DIR, f"{code}.jpg")


def is_poster_cached(code):
    return os.path.exists(get_cached_poster_path(code))


def download_poster_from_url(url, save_path, timeout=10):
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = response.read()
            if len(data) > 500:
                os.makedirs(os.path.dirname(save_path), exist_ok=True)
                with open(save_path, 'wb') as f:
                    f.write(data)
                return True
    except Exception as e:
        print(f"[PosterProxy] Download failed for {url}: {e}")
    return False


def fetch_poster(code, source_url=None):
    cache_path = get_cached_poster_path(code)

    if is_poster_cached(code):
        return cache_path

    if source_url:
        if download_poster_from_url(source_url, cache_path):
            return cache_path

    return None


def proxy_external_image(url, cache_key=None):
    if not cache_key:
        cache_key = hashlib.md5(url.encode()).hexdigest()[:16]

    cache_path = os.path.join(POSTER_CACHE_DIR, f"proxy_{cache_key}.jpg")

    if os.path.exists(cache_path):
        return cache_path

    if download_poster_from_url(url, cache_path):
        return cache_path

    return None


def get_poster_info(code):
    return {
        "cached": is_poster_cached(code),
        "path": get_cached_poster_path(code),
        "url": f"/api/posters/{code}"
    }

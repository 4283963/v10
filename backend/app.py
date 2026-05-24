from flask import Flask, jsonify, request, send_from_directory, send_file, abort
from flask_cors import CORS
from scanner import scan_movie_folder, MOVIE_DATABASE, clean_filename, get_related_movies, get_movie_by_code
from poster_proxy import fetch_poster, get_cached_poster_path, is_poster_cached, proxy_external_image
import os

app = Flask(__name__)
CORS(app)

MOVIES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'movies')
POSTERS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posters')


@app.route('/api/movies')
def get_movies():
    movies = scan_movie_folder(MOVIES_DIR)
    return jsonify(movies)


@app.route('/api/movies/<code>')
def get_movie_detail(code):
    movie = get_movie_by_code(code)
    if movie:
        return jsonify(movie)
    return jsonify({"error": "Not found"}), 404


@app.route('/api/movies/<code>/related')
def get_related(code):
    limit = request.args.get('limit', 5, type=int)
    related = get_related_movies(code, max_results=limit)
    return jsonify({
        "target_code": code,
        "related_count": len(related),
        "related": related
    })


@app.route('/api/scan', methods=['POST'])
def rescan():
    data = request.get_json()
    folder = data.get('folder', MOVIES_DIR) if data else MOVIES_DIR
    movies = scan_movie_folder(folder)
    return jsonify(movies)


@app.route('/api/posters/proxy/<code>')
def proxy_poster(code):
    cache_path = get_cached_poster_path(code)

    if os.path.exists(cache_path):
        return send_file(cache_path, mimetype='image/jpeg')

    default_path = os.path.join(POSTERS_DIR, 'default.jpg')
    if os.path.exists(default_path):
        return send_file(default_path, mimetype='image/jpeg')

    return abort(404)


@app.route('/api/posters/external', methods=['POST'])
def proxy_external_poster():
    data = request.get_json()
    url = data.get('url')
    cache_key = data.get('cache_key')

    if not url:
        return jsonify({"error": "URL is required"}), 400

    cache_path = proxy_external_image(url, cache_key)

    if cache_path and os.path.exists(cache_path):
        return send_file(cache_path, mimetype='image/jpeg')

    return jsonify({"error": "Failed to fetch image"}), 502


@app.route('/api/posters/status/<code>')
def poster_status(code):
    return jsonify({
        "code": code,
        "cached": is_poster_cached(code),
        "path": get_cached_poster_path(code)
    })


@app.route('/api/clean-filename', methods=['POST'])
def clean_filename_api():
    data = request.get_json()
    filename = data.get('filename', '')

    if not filename:
        return jsonify({"error": "filename is required"}), 400

    cleaned = clean_filename(filename)
    return jsonify({
        "original": filename,
        "cleaned": cleaned
    })


@app.route('/posters/<path:filename>')
def serve_poster(filename):
    return send_from_directory(POSTERS_DIR, filename)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

const API_BASE = ''

export async function fetchMovies() {
  const response = await fetch(`${API_BASE}/api/movies`)
  if (!response.ok) {
    throw new Error('Failed to fetch movies')
  }
  return response.json()
}

export async function fetchMovieDetail(code) {
  const response = await fetch(`${API_BASE}/api/movies/${code}`)
  if (!response.ok) {
    throw new Error('Failed to fetch movie detail')
  }
  return response.json()
}

export async function fetchRelatedMovies(code, limit = 5) {
  const response = await fetch(`${API_BASE}/api/movies/${code}/related?limit=${limit}`)
  if (!response.ok) {
    throw new Error('Failed to fetch related movies')
  }
  return response.json()
}

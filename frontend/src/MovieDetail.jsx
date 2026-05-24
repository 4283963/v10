import React, { useState } from 'react'
import { fetchMovieDetail } from './api'


export default function MovieDetail({ movie, relatedMovies = [], onClose }) {
  const [detail, setDetail] = useState(null)
  const [loading, setLoading] = useState(false)

  React.useEffect(() => {
    setLoading(true)
    fetchMovieDetail(movie.code)
      .then(data => {
        setDetail(data)
        setLoading(false)
      })
      .catch(() => {
        setLoading(false)
      })
  }, [movie.code])

  return (
    <div
      style={{
        position: 'fixed',
        top: 0,
        left: 0,
        width: '100%',
        height: '100%',
        background: 'rgba(0,0,0,0.8)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        zIndex: 100,
        animation: 'fadeIn 0.3s ease'
      }}
      onClick={onClose}
    >
      <div
        style={{
          background: 'linear-gradient(145deg, #1a1a2e 0%, #16213e 100%)',
          borderRadius: '16px',
          padding: '30px',
          maxWidth: '700px',
          width: '90%',
          maxHeight: '85vh',
          overflowY: 'auto',
          boxShadow: '0 20px 60px rgba(0,0,0,0.5)',
          border: '1px solid rgba(255,255,255,0.1)',
          animation: 'slideUp 0.4s ease',
          position: 'relative'
        }}
        onClick={(e) => e.stopPropagation()}
      >
        <div style={{ display: 'flex', gap: '20px' }}>
          <div style={{ flexShrink: 0 }}>
            <img
              src={movie.poster_url}
              alt={movie.title}
              style={{
                width: '150px',
                height: '225px',
                objectFit: 'cover',
                borderRadius: '10px',
                boxShadow: '0 10px 30px rgba(0,0,0,0.5)'
              }}
            />
          </div>

          <div style={{ flex: 1, minWidth: 0 }}>
            <h2 style={{
              color: '#fff',
              fontSize: '28px',
              fontWeight: 600,
              margin: '0 0 8px 0',
              lineHeight: 1.3
            }}>
              {movie.title}
            </h2>

            <p style={{
              color: '#888',
              fontSize: '16px',
              margin: '0 0 15px 0',
              fontStyle: 'italic'
            }}>
              {movie.en_title}
            </p>

            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '10px', marginBottom: '15px' }}>
              <span style={tagStyle}>
                📅 {detail?.year || movie.year || '未知'}
              </span>
              <span style={tagStyle}>
                🎬 {movie.code}
              </span>
              {detail?.genre && (
                <span style={tagStyle}>
                  🎭 {detail.genre}
                </span>
              )}
              {detail?.director && (
                <span style={tagStyle}>
                  🎥 {detail.director}
                </span>
              )}
            </div>

            <div style={{
              background: 'rgba(255,255,255,0.05)',
              borderRadius: '8px',
              padding: '15px',
              marginTop: '15px'
            }}>
              <h3 style={{
                color: '#e74c3c',
                fontSize: '14px',
                margin: '0 0 10px 0',
                textTransform: 'uppercase',
                letterSpacing: '1px'
              }}>
                📖 剧情简介
              </h3>
              {loading ? (
                <div style={{ color: '#888', fontSize: '14px' }}>加载中...</div>
              ) : (
                <p style={{
                  color: '#ccc',
                  fontSize: '15px',
                  lineHeight: 1.8,
                  margin: 0
                }}>
                  {detail?.summary || movie.summary}
                </p>
              )}
            </div>

            <div style={{
              background: 'rgba(255,255,255,0.05)',
              borderRadius: '8px',
              padding: '12px 15px',
              marginTop: '15px',
              display: 'flex',
              alignItems: 'center',
              gap: '10px'
            }}>
              <span style={{ fontSize: '20px' }}>📁</span>
              <span style={{ color: '#888', fontSize: '13px', wordBreak: 'break-all' }}>
                {movie.filename}
              </span>
            </div>
          </div>
        </div>

        {relatedMovies.length > 0 && (
          <div style={{
            marginTop: '25px',
            paddingTop: '20px',
            borderTop: '1px solid rgba(255,255,255,0.1)'
          }}>
            <h3 style={{
              color: '#3498db',
              fontSize: '16px',
              margin: '0 0 15px 0',
              display: 'flex',
              alignItems: 'center',
              gap: '8px'
            }}>
              ✨ 关联推荐
              <span style={{ fontSize: '12px', color: '#888', fontWeight: 'normal' }}>
                ({relatedMovies.length} 部)
              </span>
            </h3>

            <div style={{
              display: 'flex',
              gap: '12px',
              overflowX: 'auto',
              paddingBottom: '10px'
            }}>
              {relatedMovies.map((related) => (
                <div
                  key={related.code}
                  style={{
                    minWidth: '120px',
                    background: 'rgba(52, 152, 219, 0.1)',
                    borderRadius: '8px',
                    padding: '10px',
                    border: '1px solid rgba(52, 152, 219, 0.3)',
                    cursor: 'pointer',
                    transition: 'all 0.3s ease'
                  }}
                  onMouseEnter={(e) => {
                    e.currentTarget.style.background = 'rgba(52, 152, 219, 0.2)'
                    e.currentTarget.style.transform = 'translateY(-3px)'
                  }}
                  onMouseLeave={(e) => {
                    e.currentTarget.style.background = 'rgba(52, 152, 219, 0.1)'
                    e.currentTarget.style.transform = 'translateY(0)'
                  }}
                >
                  <div style={{
                    width: '100px',
                    height: '150px',
                    borderRadius: '6px',
                    overflow: 'hidden',
                    marginBottom: '8px',
                    background: '#222'
                  }}>
                    <img
                      src={related.poster_url}
                      alt={related.title}
                      style={{
                        width: '100%',
                        height: '100%',
                        objectFit: 'cover'
                      }}
                    />
                  </div>
                  <div style={{
                    color: '#fff',
                    fontSize: '12px',
                    fontWeight: 500,
                    marginBottom: '4px',
                    overflow: 'hidden',
                    textOverflow: 'ellipsis',
                    whiteSpace: 'nowrap'
                  }}>
                    {related.title}
                  </div>
                  <div style={{
                    color: '#666',
                    fontSize: '10px',
                    marginBottom: '6px'
                  }}>
                    {related.year} · {related.genre}
                  </div>
                  {related.reasons && related.reasons.length > 0 && (
                    <div style={{
                      fontSize: '10px',
                      color: '#3498db',
                      lineHeight: '1.4'
                    }}>
                      {related.reasons.slice(0, 2).map((reason, i) => (
                        <div key={i}>• {reason}</div>
                      ))}
                    </div>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}

        <button
          onClick={onClose}
          style={{
            position: 'absolute',
            top: '15px',
            right: '15px',
            background: 'rgba(255,255,255,0.1)',
            border: '1px solid rgba(255,255,255,0.2)',
            color: '#fff',
            width: '35px',
            height: '35px',
            borderRadius: '50%',
            cursor: 'pointer',
            fontSize: '18px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            transition: 'all 0.3s ease'
          }}
          onMouseEnter={(e) => {
            e.target.style.background = 'rgba(231, 76, 60, 0.8)'
          }}
          onMouseLeave={(e) => {
            e.target.style.background = 'rgba(255,255,255,0.1)'
          }}
        >
          ✕
        </button>
      </div>

      <style>{`
        @keyframes fadeIn {
          from { opacity: 0; }
          to { opacity: 1; }
        }
        @keyframes slideUp {
          from {
            opacity: 0;
            transform: translateY(30px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }
      `}</style>
    </div>
  )
}

const tagStyle = {
  background: 'rgba(231, 76, 60, 0.2)',
  color: '#e74c3c',
  padding: '4px 12px',
  borderRadius: '20px',
  fontSize: '13px',
  fontWeight: 500
}

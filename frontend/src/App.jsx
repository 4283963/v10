import React, { useState, useEffect, useRef, useMemo } from 'react'
import { Canvas, useFrame, useLoader } from '@react-three/fiber'
import { OrbitControls, Html } from '@react-three/drei'
import * as THREE from 'three'
import { fetchMovies, fetchRelatedMovies } from './api'
import MovieDetail from './MovieDetail'


function PosterPlane({ movie, position, rotation, onClick, isSelected, isRelated, index }) {
  const meshRef = useRef()
  const [hovered, setHovered] = useState(false)
  const [texture, setTexture] = useState(null)
  const glowIntensityRef = useRef(0)

  useEffect(() => {
    const loader = new THREE.TextureLoader()
    loader.load(movie.poster_url, (tex) => {
      tex.colorSpace = THREE.SRGBColorSpace
      setTexture(tex)
    })
  }, [movie.poster_url])

  useFrame(() => {
    if (meshRef.current) {
      const targetScale = hovered ? 1.15 : isSelected ? 1.3 : 1
      meshRef.current.scale.x += (targetScale - meshRef.current.scale.x) * 0.1
      meshRef.current.scale.y += (targetScale - meshRef.current.scale.y) * 0.1
      meshRef.current.scale.z += (targetScale - meshRef.current.scale.z) * 0.1

      const targetGlow = isRelated ? 0.5 : (hovered ? 0.3 : 0)
      glowIntensityRef.current += (targetGlow - glowIntensityRef.current) * 0.1

      if (meshRef.current.material && meshRef.current.material.emissiveIntensity !== undefined) {
        meshRef.current.material.emissiveIntensity = glowIntensityRef.current
      }
    }
  })

  return (
    <group position={position} rotation={rotation}>
      {isRelated && (
        <mesh position={[0, 0, -0.05]}>
          <planeGeometry args={[1.6, 2.3]} />
          <meshBasicMaterial color="#3498db" transparent opacity={0.3} />
        </mesh>
      )}
      <mesh
        ref={meshRef}
        onClick={(e) => {
          e.stopPropagation()
          onClick(movie)
        }}
        onPointerOver={(e) => {
          e.stopPropagation()
          setHovered(true)
          document.body.style.cursor = 'pointer'
        }}
        onPointerOut={() => {
          setHovered(false)
          document.body.style.cursor = 'default'
        }}
      >
        <planeGeometry args={[1.4, 2.1]} />
        {texture ? (
          <meshStandardMaterial
            map={texture}
            emissive={isRelated ? '#3498db' : (hovered ? '#333333' : '#000000')}
            emissiveIntensity={0}
          />
        ) : (
          <meshStandardMaterial color="#222222" />
        )}
      </mesh>
      <mesh position={[0, 0, -0.01]}>
        <planeGeometry args={[1.45, 2.15]} />
        <meshStandardMaterial color="#1a1a1a" />
      </mesh>
      {hovered && (
        <Html position={[0, -1.4, 0]} center distanceFactor={10}>
          <div style={{
            background: 'rgba(0,0,0,0.85)',
            padding: '6px 12px',
            borderRadius: '6px',
            color: 'white',
            fontSize: '12px',
            whiteSpace: 'nowrap',
            border: '1px solid rgba(255,255,255,0.2)'
          }}>
            {movie.title} ({movie.year})
            {isRelated && <span style={{ color: '#3498db' }}> · 推荐</span>}
          </div>
        </Html>
      )}
    </group>
  )
}


function Carousel({ movies, selectedMovie, relatedCodes, onSelect }) {
  const groupRef = useRef()
  const [autoRotate, setAutoRotate] = useState(true)
  const [targetRotation, setTargetRotation] = useState(0)

  const radius = 8
  const angleStep = (2 * Math.PI) / Math.max(movies.length, 1)

  useFrame((_, delta) => {
    if (groupRef.current && autoRotate && !selectedMovie) {
      groupRef.current.rotation.y += delta * 0.15
    }
    if (groupRef.current) {
      groupRef.current.rotation.y += (targetRotation - groupRef.current.rotation.y) * 0.05
    }
  })

  return (
    <group ref={groupRef}>
      {movies.map((movie, i) => {
        const angle = i * angleStep
        const isRelated = relatedCodes.has(movie.code)
        const baseRadius = isRelated ? 6.5 : radius
        const x = Math.sin(angle) * baseRadius
        const z = Math.cos(angle) * baseRadius
        const y = isRelated ? 0.3 : 0

        return (
          <PosterPlane
            key={movie.code + i}
            movie={movie}
            position={[x, y, z]}
            rotation={[0, angle, 0]}
            onClick={onSelect}
            isSelected={selectedMovie?.code === movie.code}
            isRelated={isRelated}
            index={i}
          />
        )
      })}
    </group>
  )
}


function Scene({ movies, selectedMovie, relatedCodes, onSelect }) {
  return (
    <>
      <ambientLight intensity={0.4} />
      <pointLight position={[10, 10, 10]} intensity={1} />
      <pointLight position={[-10, 10, -10]} intensity={0.5} />
      <pointLight position={[0, -10, 0]} intensity={0.3} />

      {relatedCodes.size > 0 && (
        <pointLight position={[0, 2, 0]} intensity={2} color="#3498db" distance={15} />
      )}

      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -2, 0]} receiveShadow>
        <circleGeometry args={[15, 64]} />
        <meshStandardMaterial color="#0a0a0a" />
      </mesh>

      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -1.99, 0]}>
        <ringGeometry args={[7, 7.5, 64]} />
        <meshBasicMaterial color="#1a1a2e" />
      </mesh>

      <Carousel
        movies={movies}
        selectedMovie={selectedMovie}
        relatedCodes={relatedCodes}
        onSelect={onSelect}
      />

      <OrbitControls
        enablePan={false}
        enableZoom={true}
        minDistance={5}
        maxDistance={20}
        minPolarAngle={Math.PI / 6}
        maxPolarAngle={Math.PI / 2}
      />
    </>
  )
}


function LoadingScreen() {
  return (
    <div style={{
      position: 'fixed',
      top: 0,
      left: 0,
      width: '100%',
      height: '100%',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      background: '#0a0a0a',
      color: '#fff',
      fontSize: '18px'
    }}>
      <div style={{ textAlign: 'center' }}>
        <div style={{
          width: '50px',
          height: '50px',
          border: '3px solid #333',
          borderTopColor: '#e74c3c',
          borderRadius: '50%',
          animation: 'spin 1s linear infinite',
          margin: '0 auto 20px'
        }} />
        <div>正在扫描电影库...</div>
        <style>{`
          @keyframes spin {
            to { transform: rotate(360deg); }
          }
        `}</style>
      </div>
    </div>
  )
}


export default function App() {
  const [movies, setMovies] = useState([])
  const [loading, setLoading] = useState(true)
  const [selectedMovie, setSelectedMovie] = useState(null)
  const [relatedCodes, setRelatedCodes] = useState(new Set())
  const [relatedMovies, setRelatedMovies] = useState([])
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchMovies()
      .then(data => {
        setMovies(data)
        setLoading(false)
      })
      .catch(err => {
        console.error('Error fetching movies:', err)
        setError(err.message)
        setLoading(false)
      })
  }, [])

  const handleSelectMovie = async (movie) => {
    setSelectedMovie(movie)

    try {
      const data = await fetchRelatedMovies(movie.code, 5)
      const codes = new Set(data.related.map(r => r.code))
      setRelatedCodes(codes)
      setRelatedMovies(data.related)
    } catch (err) {
      console.error('Error fetching related movies:', err)
      setRelatedCodes(new Set())
      setRelatedMovies([])
    }
  }

  const handleClose = () => {
    setSelectedMovie(null)
    setRelatedCodes(new Set())
    setRelatedMovies([])
  }

  if (loading) {
    return <LoadingScreen />
  }

  if (error) {
    return (
      <div style={{
        position: 'fixed',
        top: 0,
        left: 0,
        width: '100%',
        height: '100%',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        background: '#0a0a0a',
        color: '#e74c3c',
        fontSize: '18px'
      }}>
        <div style={{ textAlign: 'center' }}>
          <div style={{ fontSize: '48px', marginBottom: '20px' }}>⚠️</div>
          <div>无法连接到后端服务器</div>
          <div style={{ fontSize: '14px', color: '#888', marginTop: '10px' }}>
            请确保后端服务已启动 (端口 5001)
          </div>
        </div>
      </div>
    )
  }

  return (
    <div style={{ position: 'relative', width: '100%', height: '100%' }}>
      <Canvas
        camera={{ position: [0, 4, 12], fov: 50 }}
        style={{ background: 'linear-gradient(180deg, #0a0a1a 0%, #1a1a2e 50%, #0a0a0a 100%)' }}
      >
        <Scene
          movies={movies}
          selectedMovie={selectedMovie}
          relatedCodes={relatedCodes}
          onSelect={handleSelectMovie}
        />
      </Canvas>

      <div style={{
        position: 'absolute',
        top: '20px',
        left: '20px',
        color: '#fff',
        zIndex: 10
      }}>
        <h1 style={{
          fontSize: '28px',
          fontWeight: 300,
          margin: 0,
          textShadow: '0 2px 10px rgba(0,0,0,0.8)'
        }}>
          🎬 电影封面墙
        </h1>
        <p style={{
          fontSize: '13px',
          color: '#888',
          marginTop: '5px'
        }}>
          共 {movies.length} 部电影 | 拖拽旋转 · 滚轮缩放 · 点击封面查看详情
        </p>
        {relatedCodes.size > 0 && (
          <p style={{
            fontSize: '12px',
            color: '#3498db',
            marginTop: '8px'
          }}>
            ✨ 已找到 {relatedCodes.size} 部关联影片
          </p>
        )}
      </div>

      <div style={{
        position: 'absolute',
        bottom: '20px',
        left: '50%',
        transform: 'translateX(-50%)',
        display: 'flex',
        gap: '15px',
        zIndex: 10
      }}>
        <button
          onClick={() => {
            const canvas = document.querySelector('canvas')
            if (canvas) {
              canvas.dispatchEvent(new WheelEvent('wheel', { deltaY: -100 }))
            }
          }}
          style={buttonStyle}
        >
          🔍 放大
        </button>
        <button
          onClick={() => {
            const canvas = document.querySelector('canvas')
            if (canvas) {
              canvas.dispatchEvent(new WheelEvent('wheel', { deltaY: 100 }))
            }
          }}
          style={buttonStyle}
        >
          🔍 缩小
        </button>
        <button
          onClick={handleClose}
          style={buttonStyle}
        >
          🔙 返回
        </button>
      </div>

      {selectedMovie && (
        <MovieDetail
          movie={selectedMovie}
          relatedMovies={relatedMovies}
          onClose={handleClose}
        />
      )}
    </div>
  )
}

const buttonStyle = {
  background: 'rgba(255,255,255,0.1)',
  border: '1px solid rgba(255,255,255,0.2)',
  color: '#fff',
  padding: '10px 20px',
  borderRadius: '8px',
  cursor: 'pointer',
  fontSize: '14px',
  backdropFilter: 'blur(10px)',
  transition: 'all 0.3s ease'
}

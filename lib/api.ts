const API = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000'

export const getRankings = async () => {
  const res = await fetch(`${API}/api/rankings`)
  if (!res.ok) throw new Error('Failed to fetch rankings')
  return res.json()
}

export const getStats = async () => {
  const res = await fetch(`${API}/api/stats`)
  if (!res.ok) throw new Error('Failed to fetch stats')
  return res.json()
}

export const getMetrics = async () => {
  const res = await fetch(`${API}/api/metrics`)
  if (!res.ok) throw new Error('Failed to fetch metrics')
  return res.json()
}

export const getNetwork = async () => {
  const res = await fetch(`${API}/api/network`)
  if (!res.ok) throw new Error('Failed to fetch network')
  return res.json()
}

export const explainGene = async (gene: string) => {
  const res = await fetch(`${API}/api/explain/${gene}`)
  if (!res.ok) throw new Error('Failed to fetch gene explanation')
  return res.json()
}
import axios from 'axios'
const BASE = 'http://localhost:5000'

export async function tryon(bodyFile, clothFile) {
  const fd = new FormData()
  fd.append('body', bodyFile)
  fd.append('cloth', clothFile)
  const res = await axios.post(`${BASE}/tryon`, fd, { headers: { 'Content-Type': 'multipart/form-data' } })
  return res.data
}

export async function saveToWardrobe(image_b64, metadata={}) {
  const res = await axios.post(`${BASE}/wardrobe`, { image_b64, metadata })
  return res.data
}

export async function listWardrobe() {
  const res = await axios.get(`${BASE}/wardrobe`)
  return res.data
}

export async function deleteWardrobe(id) {
  const res = await axios.delete(`${BASE}/wardrobe/${id}`)
  return res.data
}

export async function recommend(query) {
  const res = await axios.post(`${BASE}/recommend`, { query })
  return res.data
}

async function request(url, options) {
  const response = await fetch(url, options)
  if (!response.ok) throw new Error(`HTTP ${response.status}`)
  return response.status === 204 ? null : response.json()
}

export const listRooms = () => request('/api/rooms')

// [{ id, roomName, startsAt, endsAt }], dates in ISO 8601
export const listMyBookings = () => request('/api/bookings/mine')

export const cancelBooking = (id) => request(`/api/bookings/${id}`, { method: 'DELETE' })

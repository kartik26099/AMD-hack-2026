// All deployed Python services share a single HTTPS gateway.
export function serviceUrl(service: string, localPort: number) {
  const base = process.env.NEXT_PUBLIC_AI_GATEWAY_URL?.replace(/\/+$/, "")
  if (base) return `${base}/${service}`
  if (process.env.NODE_ENV === "development") return `http://localhost:${localPort}`
  return `/services/${service}`
}

if (process.env.VERCEL === '1') {
  const required = [
    'NEXT_PUBLIC_AI_GATEWAY_URL',
  ]
  const missing = required.filter(name => !process.env[name]?.trim())
  if (missing.length) throw new Error(`Missing Vercel variables: ${missing.join(', ')}`)
  if (new URL(process.env.NEXT_PUBLIC_AI_GATEWAY_URL).protocol !== 'https:') {
    throw new Error('NEXT_PUBLIC_AI_GATEWAY_URL must use HTTPS')
  }
}

/** @type {import('next').NextConfig} */
const nextConfig = {
  eslint: {
    ignoreDuringBuilds: true,
  },
  images: {
    unoptimized: true,
  },
}

export default nextConfig

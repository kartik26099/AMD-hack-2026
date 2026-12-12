if (process.env.VERCEL === '1') {
  const required = [
    'NEXT_PUBLIC_AI_GATEWAY_URL',
    'NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY',
    'CLERK_SECRET_KEY',
    'NEXT_PUBLIC_SUPABASE_URL',
    'NEXT_PUBLIC_SUPABASE_ANON_KEY',
    'SUPABASE_SERVICE_ROLE_KEY',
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

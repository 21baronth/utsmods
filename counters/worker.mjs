const projects = new Set(['uttaf','utsroadrituals','utskangaroo','utssierra','utswagon',
  'utsvehicleworkshop','utspoicreator','utscollisionworkshop'])
const origin = 'https://21baronth.github.io'
const headers = {'Access-Control-Allow-Origin':origin,'Cache-Control':'no-store'}
const error = status => new Response(null,{status,headers})

export default {
  async fetch(request,env) {
    const path = new URL(request.url).pathname
    if (request.method === 'GET' && path === '/counts') {
      return env.COUNTS.get(env.COUNTS.idFromName('hub')).fetch(request)
    }
    const id = path.slice(1)
    if (!projects.has(id) || request.method !== 'POST') return error(404)
    if (request.headers.get('Origin') !== origin || request.body !== null) return error(403)
    const ip = request.headers.get('CF-Connecting-IP')
    if (!ip || !(await env.LIMIT.limit({key:ip+':'+id})).success) return error(429)
    return env.COUNTS.get(env.COUNTS.idFromName('hub')).fetch(request)
  }
}

export class Downloads {
  constructor(ctx) {
    this.sql = ctx.storage.sql
    this.sql.exec('CREATE TABLE IF NOT EXISTS totals (project TEXT PRIMARY KEY, n INTEGER NOT NULL)')
  }
  async fetch(request) {
    const id = new URL(request.url).pathname.slice(1)
    if (request.method === 'POST' && projects.has(id)) {
      this.sql.exec('INSERT INTO totals VALUES (?,1) ON CONFLICT(project) DO UPDATE SET n=n+1',id)
    }
    const counts = Object.fromEntries([...projects].map(key=>[key,0]))
    for (const row of this.sql.exec('SELECT project,n FROM totals')) counts[row.project]=row.n
    return Response.json(counts,{headers})
  }
}

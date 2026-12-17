const origin = 'https://21baronth.github.io'
const headers = {'Access-Control-Allow-Origin':origin,'Access-Control-Allow-Methods':'POST, OPTIONS',
  'Access-Control-Allow-Headers':'Content-Type','Cache-Control':'no-store'}
const reply = (msg,status=200)=>Response.json(msg,{status,headers})
const projects=['Under the Tweaks and Fixes','Kangaroo','SIERRA','Road Rituals','Wagon','Vehicle Workshop','POI Creator','Collision Workshop','Mod Hub']
const limits={summary:100,version:200,problem:3500,steps:2200,contact:100,screenshot:500}
export default {
  async fetch(request,env){
    const path=new URL(request.url).pathname
    const inbox=()=>env.INBOX.get(env.INBOX.idFromName('reports'))
    if(path==='/sync'){
      if(request.method!=='POST'||!env.SYNC_KEY||request.headers.get('Authorization')!=='Bearer '+env.SYNC_KEY) return reply({},403)
      return inbox().fetch(request)
    }
    if(path==='/health') return reply({ready:!!env.TURNSTILE_SECRET && !!env.SYNC_KEY})
    if(path!=='/report'||request.headers.get('Origin')!==origin) return reply({},403)
    if(request.method==='OPTIONS') return new Response(null,{headers})
    if(request.method!=='POST'||request.headers.get('Content-Type')!=='application/json') return reply({},415)
    const size=Number(request.headers.get('Content-Length'))
    if(!request.body||size>32000) return reply({error:'Report too large.'},413)
    let data
    try{
      const bytes=new Uint8Array(32000)
      let offset=0
      for await(const chunk of request.body){
        if(offset+chunk.length>bytes.length) return reply({error:'Report too large.'},413)
        bytes.set(chunk,offset)
        offset+=chunk.length
      }
      data=JSON.parse(new TextDecoder().decode(bytes.subarray(0,offset)))
    }catch{return reply({},400)}
    if(!projects.includes(data?.project)||!data.public||typeof data.token!=='string'||!data.token||data.token.length>2048) return reply({error:'Check the form and complete verification.'},400)
    const report={project:data.project}
    for(const [key,max] of Object.entries(limits)){
      if(typeof data[key]!=='string'||data[key].length>max) return reply({},400)
      report[key]=data[key].trim()
    }
    if(!report.summary||!report.problem||/[\r\n]/.test(report.summary)||report.screenshot&&!/^https:\/\/[^\s]+$/i.test(report.screenshot)) return reply({error:'Check the summary, description and screenshot URL.'},400)
    const ip=request.headers.get('CF-Connecting-IP')
    const verification=await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify',{
      method:'POST',body:new URLSearchParams({secret:env.TURNSTILE_SECRET,response:data.token,remoteip:ip})
    })
    const check=await verification.json()
    if(!check.success||check.hostname!=='21baronth.github.io'||check.action!=='bug_report') return reply({error:'Verification expired or failed. Try again.'},403)
    const fingerprint=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(env.SYNC_KEY+ip))
    const key=Array.from(new Uint8Array(fingerprint)).join('-')
    return inbox().fetch('https://internal/add',{method:'POST',body:JSON.stringify({report,key})})
  }
}
export class Inbox {
  constructor(ctx){this.sql=ctx.storage.sql
    this.sql.exec('CREATE TABLE IF NOT EXISTS queue(id TEXT PRIMARY KEY, created INTEGER, payload TEXT)')
    this.sql.exec('CREATE TABLE IF NOT EXISTS recent(iphash TEXT, created INTEGER)')
  }
  async fetch(request){
    const body=await request.json()
    const sql=this.sql
    if(new URL(request.url).pathname==='/sync'){
      if(body.ack) sql.exec('DELETE FROM queue WHERE id=?',body.ack)
      return reply(sql.exec('SELECT id,payload FROM queue ORDER BY created LIMIT 5').toArray())
    }
    const now=Date.now()
    sql.exec('DELETE FROM recent WHERE created<?',now-3600000)
    if(sql.exec('SELECT count(*) AS n FROM recent WHERE iphash=?',body.key).one().n>=4 ||
       sql.exec('SELECT count(*) AS n FROM recent').one().n>=40 ||
       sql.exec('SELECT count(*) AS n FROM queue').one().n>=200) return reply({error:'Too many reports. Please try again later.'},429)
    const id=crypto.randomUUID()
    sql.exec('INSERT INTO recent VALUES (?,?)',body.key,now)
    sql.exec('INSERT INTO queue VALUES (?,?,?)',id,now,JSON.stringify(body.report))
    return reply({id},202)
  }
}

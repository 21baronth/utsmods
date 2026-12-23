import assert from 'node:assert/strict'
import {DatabaseSync} from 'node:sqlite'
import worker,{Downloads} from '../counters/worker.mjs'

const db = new DatabaseSync(':memory:')
const sql = {exec:(query,...args)=>db.prepare(query).all(...args)}
const store = new Downloads({storage:{sql}})
let allow=true
const env = {LIMIT:{limit:()=>({success:allow})},COUNTS:{idFromName:x=>x,get:()=>store}}
const call = (path,opts) => worker.fetch(new Request('https://example.org/'+path,opts),env)
const post = {method:'POST',headers:{'CF-Connecting-IP':'192.0.2.1','Origin':'https://21baronth.github.io'}}
const read = async () => (await call('counts')).json()
const initial = await read()
assert.equal(Object.keys(initial).length,8)
assert.equal((await call('uttaf',{method:'POST'})).status,403)
assert.equal((await call('uttaf',{...post,body:'wrong'})).status,403)
assert.equal((await call('unknown',post)).status,404)
allow=false
assert.equal((await call('uttaf',post)).status,429)
assert.deepEqual(await read(),initial)
allow=true
await Promise.all(Array.from({length:30},()=>call('uttaf',post)))
assert.deepEqual(await read(),{...initial,uttaf:30})
console.log('Counters, isolation, origin checks and rate limits passed')

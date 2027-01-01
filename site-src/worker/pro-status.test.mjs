import { verifyFirebaseToken, proFromRevenueCat, isBetaTester } from './pro-status.js';
import { webcrypto as crypto } from 'node:crypto'; globalThis.crypto ||= crypto;
const { publicKey, privateKey } = await crypto.subtle.generateKey({ name:'RSASSA-PKCS1-v1_5', modulusLength:2048, publicExponent:new Uint8Array([1,0,1]), hash:'SHA-256'}, true, ['sign','verify']);
const jwk = { ...(await crypto.subtle.exportKey('jwk', publicKey)), kid:'k1' };
const u=(o)=>Buffer.from(JSON.stringify(o)).toString('base64url');
async function mk(over={}, kid='k1'){const now=Math.floor(Date.now()/1000);const h=u({alg:'RS256',kid});const p=u({aud:'mtb-explorer',iss:'https://securetoken.google.com/mtb-explorer',sub:'uid123',iat:now-10,exp:now+3000,...over});
 const sig=Buffer.from(await crypto.subtle.sign('RSASSA-PKCS1-v1_5',privateKey,new TextEncoder().encode(h+'.'+p))).toString('base64url');return h+'.'+p+'.'+sig;}
const jw=async()=>({keys:[jwk]});
console.log('ok', (await verifyFirebaseToken(await mk(),jw)).sub);
for (const [n,t] of [['exp',await mk({exp:1})],['aud',await mk({aud:'x'})],['iss',await mk({iss:'x'})],['kid',await mk({},'zz')],['tamper',(await mk()).slice(0,-3)+'AAA'],['junk','a.b']]) {
 try{await verifyFirebaseToken(t,jw);console.log('FAIL accepted',n)}catch{console.log('rejected',n)}}
const f=(b)=>async()=>({ok:true,json:async()=>b});
console.log(await proFromRevenueCat('u','s',f({subscriber:{entitlements:{pro:{expires_date:'2099-01-01T00:00:00Z'}}}})));
console.log(await proFromRevenueCat('u','s',f({subscriber:{entitlements:{pro:{expires_date:'2020-01-01T00:00:00Z'}}}})));
console.log(await proFromRevenueCat('u','s',f({subscriber:{entitlements:{}}})));

const st=(map)=>async(url)=>({status: Object.entries(map).some(([k,v])=>url.endsWith(k)&&v)?200:403});
console.log('tester',await isBetaTester({sub:'u',email:'A@b.fr',email_verified:true},'t',st({'testeursIphone/a%40b.fr':true})));
console.log('non inscrit',await isBetaTester({sub:'u',email:'a@b.fr',email_verified:true},'t',st({})));
console.log('email non vérifié',await isBetaTester({sub:'u',email:'a@b.fr',email_verified:false},'t',st({'testeursIphone/a%40b.fr':true})));
console.log('admin',await isBetaTester({sub:'u1',email:'x@y.fr'},'t',st({'admins/u1':true})));

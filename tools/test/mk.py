import os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
s=open(ROOT+'/index.html').read()
s=s.replace("const sb=window.supabase","let sb=window.supabase",1)
s=s.replace("async function askClaude(messages,system,maxTokens,draw){","""async function askClaude(messages,system,maxTokens,draw){await new Promise(r=>setTimeout(r,300));lastMeta={model:'haiku'};
return 'Ein rechtwinkliges Dreieck hat einen **90°-Winkel**. Die längste Seite heißt Hypotenuse.';}
async function askClaude_real(messages,system,maxTokens,draw){""",1)
k="$('restart').addEventListener('click',splash);";i=s.index(k)+len(k)
s=s[:i]+"""const U={id:"x",email:"mia@example.com",user_metadata:{first_name:"Mia"}};const fakeSb={from:()=>{const q={insert(){return q},select(){return q},eq(){return q},order(){return q},limit(){return q},update(){return q},upsert(){return q},delete(){return q},maybeSingle(){return Promise.resolve({data:{klasse:7,schulform:'Gymnasium',bundesland:'Sachsen',alter_jahre:12,faecher:['Mathe','Deutsch'],xp:120,streak:3,best_streak:5},error:null})},single(){return Promise.resolve({data:{id:'b1',title:'Dreieck',data:{items:[],view:{x:0,y:0,z:1},chat:[]}},error:null})},then(r,j){return Promise.resolve({data:[],error:null}).then(r,j)}};return q},functions:{invoke:()=>Promise.resolve({data:{}})},auth:{getUser:()=>Promise.resolve({data:{user:U}}),getSession:()=>Promise.resolve({data:{session:{user:U,access_token:'x'}}}),onAuthStateChange(){},signOut:()=>Promise.resolve({}),updateUser:()=>Promise.resolve({data:{},error:null})}};window.__t={show,panel,startMain,sendChat,nb:()=>newBoard(),its:()=>items,useFake(){sb=fakeSb}};\n"""+s[i:]
open(ROOT+'/t.html','w').write(s)

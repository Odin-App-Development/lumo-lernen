import asyncio,sys,os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
SB='/tmp/sbpkg/node_modules/@supabase/supabase-js/dist/umd/supabase.js'
if not os.path.exists(SB):os.system('mkdir -p /tmp/sbpkg && cd /tmp/sbpkg && npm init -y >/dev/null && npm i @supabase/supabase-js@2.49.4 >/dev/null 2>&1')
IC=os.path.join(os.path.dirname(__file__),'ic.png')
from playwright.async_api import async_playwright
W,H=int(sys.argv[1]),int(sys.argv[2]);steps=sys.argv[3:]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':W,'height':H},device_scale_factor=1)
    async def rt(route):
      u=route.request.url
      if 'supabase-js' in u: await route.fulfill(path=SB,content_type='application/javascript')
      elif 'icons8' in u: await route.fulfill(path=IC,content_type='image/png')
      elif u.startswith('file:'): await route.continue_()
      else: await route.abort()
    await pg.route('**/*',rt)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file://'+ROOT+'/t.html');await pg.wait_for_timeout(1500);print('load',errs)
    await pg.wait_for_timeout(3000);await pg.evaluate("()=>{__t.useFake();__t.show('main');__t.startMain({id:'x',email:'mia@example.com',user_metadata:{first_name:'Mia'}});}");await pg.wait_for_timeout(1200)
    n=0
    for st in steps:
      if st.startswith('js:'): await pg.evaluate("()=>{"+st[3:]+"}")
      elif st.startswith('click:'): await pg.click(st[6:])
      elif st.startswith('wait:'): await pg.wait_for_timeout(int(st[5:]))
      elif st.startswith('shot:'):
        await pg.wait_for_timeout(600);await pg.screenshot(path='/tmp/s_'+st[5:]+'.png')
    print('errs',errs)
    await b.close()
asyncio.run(main())

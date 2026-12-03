import s2,cdp,time,sys
c=s2.c
def send(text,prefix,polls=(2,5,10,18,30)):
    c.ev('''(()=>{const d=document.querySelector('main details');if(d&&d.open)d.querySelector('summary').click()})()''')
    s2.openchat(); time.sleep(6)
    e=c.ev('''(()=>{const e=document.querySelector('[contenteditable=true]');e.focus();const b=e.getBoundingClientRect();return [b.x+20,b.y+b.height/2]})()''')
    cdp.mouse(c,e[0],e[1]); time.sleep(.3)
    c.call('Input.insertText',text=text); time.sleep(.5)
    s2.cap(prefix+'-typed',0.1)
    cdp.key(c,'Enter'); t0=time.time()
    for p in polls:
        time.sleep(max(0,p-(time.time()-t0)))
        s2.cap(f'{prefix}-t{p}s',0)
        st=c.ev('''[...document.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().width>0).map(b=>(b.getAttribute('aria-label')||b.innerText).trim()).filter(t=>/approve|deny|allow|reject|stop|always|once/i.test(t)).slice(0,10)''')
        print(p,st)
        if any(x for x in st if __import__('re').search('deny|reject|approve|allow',x,2)): break
if __name__=='__main__':
    send(sys.argv[1],sys.argv[2],tuple(int(x) for x in sys.argv[3].split(',')) if len(sys.argv)>3 else (2,5,10,18,30))

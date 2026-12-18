s=open('src.html',encoding='utf-8').read()
f=open('fonts.css',encoding='utf-8').read()
open('index.html','w',encoding='utf-8').write(s.replace('/*FONTS*/',f))

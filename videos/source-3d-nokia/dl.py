import subprocess,sys,time,urllib.parse as U,hashlib
UA="Mozilla/5.0 (compatible; research-script/1.0)"
for l in sys.stdin.read().strip().splitlines():
    k,n=l.split('=',1);w='1280'
    if ';' in n:n,w=n.split(';')
    f=n.replace(' ','_');h=hashlib.md5(f.encode()).hexdigest();q=U.quote(f)
    u=f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
    c=subprocess.run(['curl','-s','-m','20','-A',UA,'-o',f'{k}.tmp','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout
    if c.startswith('200'):subprocess.run(['mv',f'{k}.tmp',f'{k}.jpg'])
    print(k,c,flush=True)
    if c.startswith('429'):break
    time.sleep(8)

import json,urllib.request as u,sys
R='linuxserver/blender'
def get(url,h={}): return u.urlopen(u.Request(url,headers=h),timeout=60)
for reg,tok in(('https://ghcr.io','https://ghcr.io/token?scope=repository:%s:pull'%R),('https://registry-1.docker.io','https://auth.docker.io/token?service=registry.docker.io&scope=repository:%s:pull'%R)):
  try:
    t=json.load(get(tok))['token'];H={'Authorization':'Bearer '+t}
    A='application/vnd.oci.image.index.v1+json,application/vnd.docker.distribution.manifest.list.v2+json'
    m=json.load(get(f'{reg}/v2/{R}/manifests/latest',{**H,'Accept':A}))
    d=[x for x in m['manifests'] if x['platform']['architecture']=='amd64'][0]['digest']
    M=json.load(get(f'{reg}/v2/{R}/manifests/{d}',{**H,'Accept':'application/vnd.oci.image.manifest.v1+json,application/vnd.docker.distribution.manifest.v2+json'}))
    for l in M['layers']: print(l['digest'],l['size'],l['mediaType'])
    L=max(M['layers'],key=lambda l:l['size'])
    r=get(f"{reg}/v2/{R}/blobs/{L['digest']}",H); print(r.status,r.url[:60])
    f=open('layer.tgz','wb')
    while b:=r.read(1<<22): f.write(b)
    print('ok');break
  except Exception as e: print(reg,e)

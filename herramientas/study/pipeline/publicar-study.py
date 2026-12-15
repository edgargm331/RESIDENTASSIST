import tempfile, subprocess, sys, hashlib, difflib
def g(*args,env=None,stdin=None):
 return subprocess.run(['git','-c','http.sslBackend=openssl',*args],input=stdin,stdout=subprocess.PIPE,env=env,check=True).stdout
def git(*args,**kwargs):return g(*args,**kwargs).decode('utf8').strip()
def pushing(desc,paths,old,new,execute=False):
 base=git('rev-parse','HEAD')
 assert git('branch','--show-current')=='main'
 remote=git('ls-remote','origin','refs/heads/main').split()[0]
 print('Local y remoto',base,remote)
 assert remote==base
 shared=['index.html','CLAUDE.md','pruebas/e2e_ra.cjs']
 files=paths+shared
 assert not git('diff','--cached','--name-only','--',*files)
 with tempfile.TemporaryDirectory() as tmp:
  env={**os.environ,'GIT_INDEX_FILE':str(pathlib.Path(tmp)/'stage')}
  g('read-tree',base,env=env)
  g('add','--',*paths,env=env)
  for name in shared:
   before=g('show',base+':'+name).decode('utf8')
   current=pathlib.Path(name).read_text(encoding='utf8')
   if name=='index.html':
    find='version: "v'+old+'",'
    newv='version: "v'+new+'",'
    if find in before:
     anchor=before.index(find)
     assert before.count(find)==1 and newv in current and 'study' in before[anchor-400:anchor].lower()
     after=before.replace(find,newv)
    else:
     assert newv in before
     after=before
   else:
    def getkind(line):
     if name=="CLAUDE.md" and line.startswith('| study | Resident Study |'):return 'study'
     if name=="pruebas/e2e_ra.cjs":
      if "lessons: document.querySelectorAll('#temario-list" in line:return 'ls'
      if "ok('Study v" in line and 'stInfo.topics' in line:return 'count'
      if "const stCache =" in line:return 'cache'
      if "ok('Study: caché study-" in line:return 'cachetest'
     return ''
    options={getkind(l):l for l in current.splitlines() if getkind(l)}
    assert len(options)==(1 if name=='CLAUDE.md' else 4),options.keys()
    lines=before.splitlines()
    after='\n'.join(options[getkind(l)] if getkind(l) else l for l in lines)+'\n'
    assert 'v'+new in after
   if before!=after:
    h=git('hash-object','-w','--stdin',stdin=after.encode())
    mode=git('ls-tree',base,'--',name).split()[0]
    g('update-index','--add','--cacheinfo',mode,h,name,env=env)
  print(git('diff','--cached','--stat',env=env))
  g('diff','--cached','--check',env=env)
  touched=git('diff','--cached','--name-only',env=env).splitlines()
  assert all(x.startswith('apps/study/') or x in shared or x.startswith('pruebas/e2e_study') or x.startswith('pruebas/study-') for x in touched)
  patch=git('diff','--cached','--unified=0','--',*shared,env=env)
  print('\n'.join(l[:120] for l in patch.splitlines() if l.startswith('+') and not l.startswith('+++')))
  tree=git('write-tree',env=env)
  (d/'stage-tree').write_text(tree)
  if not execute: return
  assert execute==tree
  assert base==git('rev-parse','HEAD') and not git('diff','--cached','--name-only','--',*touched)
  sha=git('commit-tree',tree,'-p',base,'-m',desc)
  print('Commit',sha)
  (d/'study-head').write_text(sha)
  g('update-ref','-m',desc,'refs/heads/main',sha,base)
  g('restore','--source='+sha,'--staged','--',*touched)
  g('push','origin',sha+':refs/heads/main')
  assert git('ls-remote','origin','refs/heads/main').split()[0]==sha
  print('Publicado',sha)

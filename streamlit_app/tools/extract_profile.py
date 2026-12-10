"""One-off: pull profile, experience, skills, projects and publications out of the Hugo content into data/profile.yaml.
Run from the repo root: python streamlit_app/tools/extract_profile.py
Note: re-running overwrites data/profile.yaml, so only do it before hand-editing that file."""
import re, yaml
from pathlib import Path
def fm(p):
    t=Path(p).read_text(encoding='utf-8'); m=re.match(r'^---\s*\n(.*?)\n---[ \t]*(?:\n(.*))?$',t,re.S); return yaml.safe_load(m.group(1)), (m.group(2) or '')
a,bio=fm('content/authors/admin/_index.md')
exp,_=fm('content/home/experience.md'); acc,_=fm('content/home/accomplishments.md'); sk,_=fm('content/home/skills.md')
pub,_=fm('content/publication/journal-article/index.md')
projs=[]
for d in sorted(Path('content/project').iterdir()):
    p,body=fm(d/'index.md')
    img=next(iter(d.glob('featured.*')),None)
    dst=None
    if img:
        Path('streamlit_app/assets/projects').mkdir(parents=True,exist_ok=True)
        dst=f'assets/projects/{d.name.lower()}{img.suffix}'; Path('streamlit_app/'+dst).write_bytes(img.read_bytes())
    projs.append({'title':p['title'].rstrip('.'),'summary':(p.get('summary') or '').strip(),'link':p.get('external_link'),'image':dst,'date':str(p.get('date') or '')})
projs.sort(key=lambda x:x['date'],reverse=True)
icon_map={'twitter':'Twitter','github':'GitHub','linkedin':'LinkedIn'}
profile={
 'name':a['title'],'role':a['role'],
 'bio':bio.strip(),
 'email':a['email'],
 'interests':a['interests'],
 'education':[{'degree':c['course'],'institution':c['institution']} for c in a['education']['courses']],
 'social':[{'label':icon_map[s['icon']],'url':s['link']} for s in a['social'] if s['icon'] in icon_map],
 'skills':[f['name'] for f in sk['feature']],
 'experience':[{'title':e['title'],'company':e['company'],'company_url':e['company_url'],'location':e['location'],'start':e['date_start'],'end':e.get('date_end'),'description':e['description'].strip()} for e in sorted(exp['experience'],key=lambda e:e['date_start'],reverse=True)],
 'accomplishments':[{'title':i['title'],'organization':i['organization'],'organization_url':i['organization_url'],'start':i['date_start'],'end':i['date_end'] or None,'description':i['description'] or None,'certificate_url':i['certificate_url'] or None} for i in acc['item']],
 'projects':projs,
 'publications':[{'title':pub['title'],'authors':['Sandesh Sharma' if x=='admin' else x for x in pub['authors']],'venue':pub['publication'].strip('*'),'date':str(pub['date']),'abstract':pub['abstract'],'url':pub.get('url_pdf')}],
 'resume':None,
}
class D(yaml.SafeDumper): pass
def clean(s):
    import re as _r
    return _r.sub(r'\n{3,}','\n\n','\n'.join(l.strip() for l in s.splitlines())).strip()
D.add_representer(str,lambda d,s0:(lambda s: d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else None))(clean(s0)) if True else None)
# d.represent_scalar('tag:yaml.org,2002:str',s,style='|' if '\n' in s else None))
open('streamlit_app/data/profile.yaml','w').write('# All site content except blog posts lives here. Edit this file to update the site.\n# resume: set to a path under assets/ (e.g. assets/resume.pdf) to show a download button.\n'+yaml.dump(profile,Dumper=D,sort_keys=False,allow_unicode=True,width=1000))
b=Path('content/bucket_list/index.Rmd').read_text(encoding='utf-8')
b=re.sub(r'^---.*?\n---\s*\n','',b,flags=re.S).replace(':wink:','😉')
Path('streamlit_app/content/pages/bucket_list.md').write_text(b.strip()+'\n',encoding='utf-8')

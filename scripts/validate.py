from pathlib import Path
import json
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
def require(condition, message):
    if not condition: raise ValueError(message)

def validate(root=ROOT):
    skills = sorted((root/'skills').glob('*/SKILL.md'))
    require(bool(skills), 'No skills found')
    names = set()
    for f in skills:
        parts = f.read_text().split('---\n', 2)
        require(len(parts)==3 and not parts[0], f'Invalid frontmatter: {f}')
        meta = yaml.safe_load(parts[1])
        require(isinstance(meta, dict), f'Invalid metadata: {f}')
        name = meta.get('name')
        require(isinstance(name,str) and name==f.parent.name and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) and len(name)<=64, f'Invalid name: {f}')
        desc = meta.get('description')
        require(isinstance(desc,str) and 0<len(desc.strip())<=1024, f'Invalid description: {f}')
        require(bool(parts[2].strip()), f'Empty body: {f}')
        names.add(name)
    stages = re.findall(r'^\d+\. (hunt-[a-z-]+)$',(root/'skills/hunt/pipeline.md').read_text(),re.M)
    require(len(stages)==len(set(stages)) and set(stages)==names-{'hunt'}, 'Pipeline coverage mismatch')
    manifests = [json.loads((root/p).read_text()) for p in ('.claude-plugin/plugin.json','.cursor-plugin/plugin.json')]
    require(all(m.get('name')=='hunt' and re.fullmatch(r'\d+\.\d+\.\d+',m.get('version','')) for m in manifests),'Invalid manifest identity')
    require(manifests[0]['version']==manifests[1]['version'],'Version mismatch')
    market=json.loads((root/'.claude-plugin/marketplace.json').read_text())
    require(any(p.get('name')=='hunt' and p.get('source')=='./' for p in market['plugins']),'Marketplace entry mismatch')
    print(f'Validated {len(skills)} skills, pipeline coverage and local manifest consistency')

if __name__=='__main__': validate()

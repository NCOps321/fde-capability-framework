from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
paths=json.loads((root/'catalog/golden-paths.json').read_text(encoding="utf-8"))
profile=json.loads((root/'catalog/cloudflare-first-paths.json').read_text(encoding="utf-8"))
expected={f'{p}-{i:02d}' for p,n in [('AI',20),('PL',12),('INT',10)] for i in range(1,n+1)}
assert len(paths)==42 and {p['id'] for p in paths}==expected
assert len(profile)==42 and {p['id'] for p in profile}==expected
for p in paths:
    assert (root/p['profile_path']).is_file()
    assert (root/'docs/cookbooks'/f"{p['id'].lower()}.md").is_file()
for p in profile:
    for recipe in p['recipes']:
        assert (root/'docs/implementations/cloudflare-first/recipes'/f'{recipe.lower()}.md').is_file()
assert len(list((root/'docs/playbooks').glob('*.md')))==8
for f in [root/'README.md',*list((root/'docs').rglob('*.md'))]:
    for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding="utf-8")):
        if '://' in link or link.startswith('#'): continue
        assert (f.parent/link.split('#')[0]).exists(),(f,link)
print('PASS: 42 cookbook/profile IDs, recipe references, eight playbooks and local Markdown links/images')

ce=json.loads((root/'catalog/capability-enablement.json').read_text(encoding="utf-8"))
assert len(ce)==1 and ce[0]['id']=='CE-01' and ce[0]['optional'] is True
for key in ('guide','template','asset'): assert (root/ce[0][key]).is_file()
print('PASS: CE-01 optional path references')

story = (root / "website/index.html").read_text(encoding="utf-8")
resources = re.findall(r'L\("[^"]+","([^"]+)"\)', story)
assert len(resources) >= 9
for resource in resources:
    assert (root / resource).is_file(), resource
assert "https://ncops321.github.io/fde-capability-framework/assessment/" in story
assert (root / "tools/maturity-assessment/index.html").is_file()
assert len(re.findall(r'\{img:\d+,', story)) == 9
print(f"PASS: nine story scenes, {len(resources)} repository links and assessment")

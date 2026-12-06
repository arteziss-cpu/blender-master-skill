"""Validate repository-local Markdown links without external dependencies."""
from pathlib import Path
from urllib.parse import unquote,urlsplit
import re

ROOT=Path(__file__).resolve().parents[1]
def validate(root=ROOT):
    checked=0;errors=[]
    for source in root.rglob('*.md'):
        if any(part.startswith('.') for part in source.relative_to(root).parts[:-1]):
            continue
        content=re.sub(r'```[\s\S]*?```','',source.read_text(encoding='utf8'))
        for raw in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',content):
            target=raw.strip().strip('<>')
            if urlsplit(target).scheme or target.startswith('#'):continue
            destination=(source.parent/unquote(target.split('#',1)[0])).resolve()
            checked+=1
            if not destination.is_relative_to(root.resolve()) or not destination.exists():
                errors.append(f'{source.relative_to(root)}: {target}')
    return checked,errors

if __name__=='__main__':
    count,errors=validate()
    if errors:raise SystemExit('\n'.join(errors))
    print(f'DOCUMENTATION_VALIDATION: PASS ({count} local links)')

"""Local pattern scan of non-ignored worktree files and all reachable Git objects.

Only finding names/paths are printed, never credential values. Not a proof of absence.
"""
from pathlib import Path
import re
import subprocess
import sys

RULES={
    'Google API key':rb'AIza[0-9A-Za-z_-]{35}',
    'GitHub token':rb'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})',
    'OpenAI-style key':rb'sk-(?:proj-)?[A-Za-z0-9_-]{24,}',
    'AWS access identifier':rb'(?:AKIA|ASIA)[A-Z0-9]{16}',
    'private key':rb'-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----',
}
ASSIGNMENT=re.compile(rb'''(?i)\b[a-z_]*(?:api[_-]?key|secret|token|password)[a-z_]*["']?\s*[:=]\s*["']([^"'\r\n]{8,})["']''')
PLACEHOLDERS=(b'your',b'fake',b'test',b'not-real',b'invalid',b'example',b'invented',b'synthetic',b'dummy',b'placeholder',b'replace',b'sentinel')


def detect(data):
    names={name for name,pattern in RULES.items() if re.search(pattern,data)}
    for match in ASSIGNMENT.finditer(data):
        value=match.group(1).lower()
        if not value.startswith(PLACEHOLDERS) and not any(c in value for c in [b' ',b'${',b'{',b'\\',b'(']):
            names.add('credential assignment')
    return sorted(names)


def scan(root):
    def git(*args):return subprocess.run(['git',*args],cwd=root,check=True,capture_output=True).stdout
    names=git('ls-files','--cached','--others','--exclude-standard','-z').decode().split('\0')
    findings=set();worktree=0
    for name in set(names)-{''}:
        path=root/name
        if not path.is_file():continue
        worktree+=1
        for rule in detect(path.read_bytes()):findings.add((name,rule))
        if path.name=='.env' or path.name.startswith('.env.') and path.name!='.env.example':findings.add((name,'tracked or unignored environment file'))
    objects=git('rev-list','--objects','--all').decode().splitlines()
    labels={line.split(' ',1)[0]:line.split(' ',1)[1] if ' ' in line else 'commit/tag' for line in objects}
    query='\n'.join(labels)+'\n'
    metadata=subprocess.run(['git','cat-file','--batch-check'],input=query.encode(),cwd=root,check=True,capture_output=True).stdout.decode().splitlines()
    selected=[line.split()[0] for line in metadata if len(line.split())==3 and line.split()[1] in {'blob','commit','tag'}]
    process=subprocess.Popen(['git','cat-file','--batch'],cwd=root,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try:
        for oid in selected:
            process.stdin.write((oid+'\n').encode());process.stdin.flush()
            header=process.stdout.readline().split();size=int(header[2])
            data=process.stdout.read(size);process.stdout.read(1)
            for rule in detect(data):findings.add(('history:'+labels[oid],rule))
        process.stdin.close()
        if process.wait(timeout=30):raise ValueError('Git object scan failed')
    finally:
        if process.poll() is None:process.kill();process.wait()
    ignored=subprocess.run(['git','check-ignore','.env','BriefReady_MVP/.env'],cwd=root,capture_output=True,text=True)
    if ignored.returncode!=0 or len(ignored.stdout.splitlines())!=2:findings.add(('.env','environment ignore rule absent'))
    return worktree,len(selected),sorted(findings)


def main():
    try:files,objects,findings=scan(Path(__file__).resolve().parents[1])
    except (OSError,ValueError,subprocess.SubprocessError):print('FAIL secret scan could not complete');return 1
    print(f'Scanned {files} worktree files and {objects} reachable history objects; values redacted.')
    for name,rule in findings:print('FINDING '+name+' - '+rule)
    print('FAIL secrets scan' if findings else 'PASS secrets scan; .env ignored (pattern-based, not exhaustive)')
    return 1 if findings else 0


if __name__=='__main__':sys.exit(main())

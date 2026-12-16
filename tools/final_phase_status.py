"""Rules-only release smoke check. Run: python tools/final_phase_status.py URL."""
import argparse
import json
import sys
from urllib import error, parse, request

VERSION='0.5.0'
TEXT='Build a website with a contact form.'


def check(base_url,timeout=75,opener=None):
    url=parse.urlsplit(base_url)
    if (url.scheme not in {'http','https'} or not url.hostname or url.username or url.password
            or url.query or url.fragment or url.path not in {'','/'}):
        raise ValueError('Supply an HTTP(S) origin without credentials, query or path')
    origin=base_url.rstrip('/')
    opener=opener or request.urlopen

    def fetch(path,data=None):
        body=None if data is None else json.dumps(data).encode('utf-8')
        req=request.Request(origin+path,data=body,headers={'Accept':'application/json','Content-Type':'application/json'})
        with opener(req,timeout=timeout) as response:
            if response.status!=200:raise ValueError('Unexpected HTTP status')
            return json.loads(response.read(1024*1024).decode('utf-8'))

    def health():
        return fetch('/health').get('status')=='ok'

    def version():
        return fetch('/openapi.json').get('info',{}).get('version')==VERSION

    def analyze():
        data=fetch('/api/analyze',{'text':TEXT,'use_ai':False})
        return (data.get('ai',{}).get('status') in {'not_requested','not_configured'}
                and isinstance(data.get('requirements'),list)
                and any(r.get('key')=='website' and isinstance(r.get('quote'),str)
                        and r['quote'] and r['quote'] in TEXT for r in data['requirements']))

    results=[]
    for label,operation in [('health',health),('version '+VERSION,version),('synthetic analyze (use_ai=false)',analyze)]:
        try:passed=bool(operation())
        except (error.URLError,OSError,ValueError,TypeError,AttributeError,KeyError):passed=False
        results.append((label,passed))
    return results


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('url',help='Service origin, e.g. http://127.0.0.1:8011')
    parser.add_argument('--timeout',type=float,default=75,help='Seconds per request; default allows a cold start')
    args=parser.parse_args(argv)
    if not 0<args.timeout<=300:parser.error('timeout must be greater than zero and at most 300')
    try:results=check(args.url,args.timeout)
    except ValueError:
        print('FAIL URL (use an HTTP(S) origin without credentials)');return 1
    for label,passed in results:print(('PASS ' if passed else 'FAIL ')+label)
    return 0 if all(passed for _,passed in results) else 1


if __name__=='__main__':sys.exit(main())

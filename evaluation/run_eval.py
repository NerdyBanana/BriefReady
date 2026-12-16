"""Offline, frozen-product clarification evaluation. No server or provider calls."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent


def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest()


def original_result_matches(raw,expected):
    # Git checkouts convert JSON formatting newlines on Windows/Linux. String
    # values use escaped newlines; no semantic JSON content is rewritten here.
    lf=raw.replace(b'\r\n',b'\n')
    return any(hashlib.sha256(data).hexdigest()==expected for data in (raw,lf,lf.replace(b'\n',b'\r\n')))


def load_cases():
    manifest=json.loads((HERE/'manifest.json').read_text(encoding='utf-8'))
    revision_path=HERE/'policy_revision.json'
    revision=json.loads(revision_path.read_text(encoding='utf-8')) if revision_path.exists() else None
    if revision:
        if revision.get('schema')!=1 or revision.get('baseline_manifest_sha256')!=digest(HERE/'manifest.json'):
            raise ValueError('Policy revision baseline differs')
        if not set(revision['overrides']) <= {'BriefReady_MVP/static/clarification.js','BriefReady_MVP/app.py'}:
            raise ValueError('Unauthorised policy revision file')
        record=json.loads((HERE/'execution_record.json').read_text(encoding='utf-8'))
        if not original_result_matches((HERE/'results.json').read_bytes(),record['first_result_sha256']):
            raise ValueError('Original before-fix results changed')
    for name,expected in manifest['frozen_files'].items():
        if revision:expected=revision['overrides'].get(name,expected)
        if digest(ROOT/name)!=expected:raise ValueError('Product freeze differs: '+name)
    dev,held=manifest['development'],manifest['held_out']
    if set(dev)&set(held):raise ValueError('Split overlap')
    cases=[]
    for split,paths in [('development',dev),('held_out',held)]:
        for name in paths:
            path=(HERE/name).resolve()
            if not path.is_relative_to((HERE/'cases').resolve()):raise ValueError('Case outside case directory')
            if digest(path)!=manifest['case_sha256'][name]:raise ValueError('Frozen case changed: '+name)
            case=json.loads(path.read_text(encoding='utf-8'))
            if case['split']!=split or not case['labels']['by']:raise ValueError('Missing split/label provenance')
            if set(case['labels']['rationale'])!=set(case['critical']):raise ValueError('Critical rationale missing')
            if len(case['critical'])!=len(set(case['critical'])):raise ValueError('Duplicate critical labels')
            cases.append(case)
    if len({c['id'] for c in cases})!=len(cases) or len({c['project_id'] for c in cases})!=len(cases):raise ValueError('Project/ID leakage')
    if len(cases)<24:raise ValueError('At least 24 projects required')
    if revision:manifest['_revision']=revision
    return manifest,cases


def calibration(cases):
    forecasts=[f for c in cases for f in c['new']['forecasts'] if f['scored']]
    if not forecasts:return {'n':0,'brier':None,'ece_5_bins':None}
    brier=0;bins=[[] for _ in range(5)]
    for f in forecasts:
        ps=f['probabilities'];observed=f['observed']
        brier+=sum((ps.get(k,0)-(k==observed))**2 for k in set(ps)|{observed})
        top=max(sorted(ps),key=lambda k:ps[k]);confidence=ps[top]
        bins[min(4,int(confidence*5))].append((confidence,int(top==observed)))
    ece=sum(abs(sum(p for p,_ in b)/len(b)-sum(a for _,a in b)/len(b))*len(b)/len(forecasts) for b in bins if b)
    return {'n':len(forecasts),'brier':brier/len(forecasts),'ece_5_bins':ece,
        'unmodelled_excluded':sum(not f['scored'] for c in cases for f in c['new']['forecasts'])}


def summarise(cases):
    result={'cases':len(cases),'critical_labels':sum(len(c['critical']) for c in cases)}
    for algorithm in ['old','new']:
        result[algorithm]={k:sum(len(c[algorithm][k]) if isinstance(c[algorithm][k],list) else c[algorithm][k] for c in cases)
            for k in ['questions_asked','missed','errors']}
    complete=[c for c in cases if c['critical'] and not c['old']['missed'] and not c['new']['missed']]
    result['matched_full_coverage']={'cases':len(complete),**{a:sum(c[a]['prefix_to_full_critical_coverage'] for c in complete) for a in ['old','new']}}
    result['equal']=[];result['worse']=[];result['better']=[]
    for c in cases:
        old=(c['old']['questions_asked'],len(c['old']['missed']),len(c['old']['errors']))
        new=(c['new']['questions_asked'],len(c['new']['missed']),len(c['new']['errors']))
        category='equal' if old==new else 'worse' if any(n>o for n,o in zip(new,old)) else 'better'
        result[category].append(c['id'])
    result['calibration']=calibration(cases)
    return result


def report(data):
    lines=['# Clarification evaluation results','',
      'Product frozen at commit 7697b8d before new case authoring; SHA-256 source/case fingerprints are in manifest.json. No product rules, priors, ranking or UI changed for this task. No held-out results were used to tune them.','',
      '## Method and labels','',
      '32 distinct synthetic projects, 16 development / 16 held-out. Codex (AI assistant) authored the annotations; no independent human review. Eight development projects extend the previously seen fixtures. New held-out projects were authored after product freeze and never used to tune product logic. This is procedural holdout, not independent blind validation: the author knew the product and domains overlap. Each JSON records message, answers, critical/acceptable/already-stated decisions and label provenance/rationale.','',
      'Both arms use the same in-process rules-only build_analysis input (use_ai=False). The old arm uses the verbatim Round 2 rebuild function from 1e122b8; the new arm uses the unchanged production planner and current reviewed-graph rebuild. A fixture reviewer supplies answers/status/exclusion choices. No free-text answer understanding is scored. No approvals or prices are generated. Chromium runs offline with requests blocked; no HTTP server/provider is used.','',
      'Ask each unattempted question at most once, until its queue has no new questions (80-step safety limit). Undecided answers remain unresolved and are not asked repeatedly; asking a critical decision counts as coverage, not agreement. Critical missed = labelled required decision never asked. Clarification errors count duplicate mapped questions, questions already answered in the intake, or questions outside critical/acceptable labels (one error per question). Custom/manual keys map conservatively to custom_scope only; generic questions receive no credit for unstated specific custom decisions. These error counts are question-applicability labels, not NLP accuracy.','',
      '## Queue completion results','',
      '| Split | Cases | Critical labels | Old questions | New questions | Old missed | New missed | Old errors | New errors |','| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    for split,s in data['summary'].items():
        lines.append(f"| {split} | {s['cases']} | {s['critical_labels']} | {s['old']['questions_asked']} | {s['new']['questions_asked']} | {s['old']['missed']} | {s['new']['missed']} | {s['old']['errors']} | {s['new']['errors']} |")
    lines+=['','## Comparable critical-decision coverage','',
      'Queue totals above include all cases and must be read alongside misses/errors. To compare ranking at equal complete coverage, the following uses only nonempty-critical cases where both algorithms asked every required decision. It counts each queue prefix through the last critical decision; it excludes cases with zero critical decisions or any miss. The excluded cases remain in the main table, so reduced coverage is never presented as a question saving.','',
      '| Split | Matched complete cases | Old prefix questions | New prefix questions |','| --- | ---: | ---: | ---: |']
    for split,s in data['summary'].items():
        m=s['matched_full_coverage'];lines.append(f"| {split} | {m['cases']} | {m['old']} | {m['new']} |")
    lines+=['','## Equal or worse cases','',
      'Equal = identical question/miss/error counts. Worse = any new count exceeds the old count, even when another metric improves; this includes tradeoffs. Better requires no count worse and at least one lower. Counts do not measure usability or answer burden.','',
      '| Project | Split | Old Q / missed / errors | New Q / missed / errors | Why equal or worse |','| --- | --- | --- | --- | --- |']
    for c in data['cases']:
        s=data['summary'][c['split']]
        if c['id'] not in s['equal']+s['worse']:continue
        trip=lambda a:f"{c[a]['questions_asked']} / {len(c[a]['missed'])} / {len(c[a]['errors'])}"
        why='Equal totals: same applicable queue or shared rule/generic-clarification limits.'
        if c['id'] in s['worse']:why='Tradeoff/regression: inspect misses '+', '.join(c['new']['missed'])+' and per-question errors in results.json; fewer questions alone is not success.'
        lines.append(f"| {c['id']} | {c['split']} | {trip('old')} | {trip('new')} | {why} |")
    lines+=['','## Probability scoring (new arm only)','',
      'Score only actual information-gain answer distributions with a modelled fixture answer. Heuristic priorities are never probabilities. Undecided/unmodelled answers and deterministic fallback are unscored. Multiclass Brier is a proper probability score, not proof of calibration. ECE uses five equal-width bins of top-label confidence; both are descriptive on a tiny, synthetic, correlated sample. Old checklist has no probabilities and no calibration score.','',
      '| Split | Forecasts scored | Brier | Top-label ECE (5 bins) |','| --- | ---: | ---: | ---: |']
    for split,s in data['summary'].items():
        p=s['calibration'];fmt=lambda x:'N/A' if x is None else f'{x:.6f}'
        lines.append(f"| {split} | {p['n']} | {fmt(p['brier'])} | {fmt(p['ece_5_bins'])} |")
    lines+=['','## What these numbers do not show','',
      '- No general accuracy, real client question savings, dispute reduction, production latency or independent probability calibration is established.',
      '- Synthetic AI labels may be wrong and were authored with product knowledge. Unique projects do not remove shared-domain/template similarity. No team member is claimed to have reviewed them.',
      '- The controlled reviewer supplies structured choices and confirmations. Misses combine extraction/domain coverage and planner branching limits; they do not isolate ranking causally.',
      '- A question being asked does not mean it was answered, understood, approved or priced. Generic custom prompts are deliberately not credited as resolving every specific need.',
      '- Per-question calibration observations within one project are correlated; small bins and selected outcomes cannot validate expert priors for a real population.',
      '- Product hashes are checked on every run. Correcting evaluation plumbing does not permit case relabelling or product tuning after held-out inspection. Raw traces are in results.json.','',
      '## Reproduce','',
      'From the repository root: `.\\.venv2\\Scripts\\python.exe evaluation\\run_eval.py` (Windows), or `python evaluation/run_eval.py` in an environment with the pinned app/development dependencies and installed Playwright Chromium. No installation or network is performed by the command. `--split development` avoids held-out execution; `--output-dir PATH` isolates generated reports.','']
    known=HERE/'KNOWN_LIMITATION.md'
    if known.exists():
        lines[2:2]=[known.read_text(encoding='utf-8').replace('# Known limitation','## Known limitation',1),'']
    if data.get('revision'):
        # Keep the first raw measurement immutable; compare the same labels.
        before=json.loads((HERE/'results.json').read_text(encoding='utf-8'))
        intro=['## Before fix / after fix','',
          '**The held-out set informed this fix, so it is no longer a clean test.** No original case or label was edited. Regression projects live outside both splits. After-fix results are diagnostic reruns, not independent validation.','',
          '| Split | Arm | Before questions / missed / errors | After questions / missed / errors |',
          '| --- | --- | --- | --- |']
        for split,summary in data['summary'].items():
            for arm in ['old','new']:
                b=before['summary'][split][arm];a=summary[arm]
                intro.append(f"| {split} | {arm} | {b['questions_asked']} / {b['missed']} / {b['errors']} | {a['questions_asked']} / {a['missed']} / {a['errors']} |")
        intro+=['','Original before-fix raw data: results.json (unchanged SHA-256 recorded in execution_record.json). Current source fingerprints: policy_revision.json, an explicit override of only the enquiry policy and release metadata; manifest.json and all case hashes remain frozen.','',
          'The following tables describe the **after-fix** run. Extra questions and errors relative to the original labels are reported without relabelling. The original product and first evaluation were frozen at 7697b8d; this authorised policy change supersedes that product freeze for the listed files only.','']
        intro+=['### Tradeoffs against before fix','',
          'The retained question fixes the named-slot miss, but also adds availability questions where the original labels did not require them. These extra labelled errors remain visible. Equal/worse categories later in this report compare with the old checklist, not with the before-fix planner.','',
          '| Changed project | Before new Q / missed / errors | After new Q / missed / errors |',
          '| --- | --- | --- |']
        originals={c['id']:c for c in before['cases']}
        for case in data['cases']:
            b=originals[case['id']]['new'];a=case['new']
            counts=lambda x:(x['questions_asked'],len(x['missed']),len(x['errors']))
            if counts(b)!=counts(a):intro.append('| '+case['id']+' | '+' / '.join(map(str,counts(b)))+' | '+' / '.join(map(str,counts(a)))+' |')
        intro.append('')
        lines[2:2]=intro
        lines=[line.replace('No product rules, priors, ranking or UI changed for this task. No held-out results were used to tune them.',
                  'The enquiry availability policy was subsequently fixed with knowledge of held-out results; priors and ranking formulas remain unchanged.')
               .replace('New held-out projects were authored after product freeze and never used to tune product logic.',
                  'Originally, held-out projects were authored after product freeze; their results later informed this explicit policy fix.')
               .replace('the unchanged production planner','the production planner with the documented enquiry-retention fix')
               .replace('Correcting evaluation plumbing does not permit case relabelling or product tuning after held-out inspection.',
                  'The explicitly authorised policy fix invalidates clean held-out status; further tuning needs fresh independent cases.') for line in lines]
    return '\n'.join(lines)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--split',choices=['development','held_out','all'],default='all')
    parser.add_argument('--output-dir',type=Path)
    args=parser.parse_args();manifest,cases=load_cases()
    default_output=args.output_dir is None
    args.output_dir=args.output_dir or (HERE/'after_fix' if manifest.get('_revision') else HERE)
    if manifest.get('_revision') and args.output_dir.resolve()==HERE.resolve():
        parser.error('Use a separate output directory; original before-fix results are immutable')
    cases=[c for c in cases if args.split=='all' or c['split']==args.split]
    os.environ['GEMINI_API_KEY']=''
    if 'PLAYWRIGHT_BROWSERS_PATH' not in os.environ:
        cache=Path.home()/'AppData/Local/ms-playwright'
        if cache.exists():os.environ['PLAYWRIGHT_BROWSERS_PATH']=str(cache)
    sys.path.insert(0,str(ROOT/'BriefReady_MVP'))
    import app as backend
    def forbidden(*_args,**_kwargs):raise AssertionError('Provider must never run during evaluation')
    backend.gemini=forbidden
    from playwright.sync_api import sync_playwright
    app_source=(ROOT/'BriefReady_MVP/static/app.js').read_text(encoding='utf-8')
    start=app_source.index('function rebuildReviewedGraph() {');end=app_source.index('\nfunction reviewUpdated()',start)
    rebuild='window.currentRebuild=function(s){'+app_source[start:end]+';rebuildReviewedGraph();return s;};'
    with sync_playwright() as p:
        browser=p.chromium.launch(args=['--disable-background-networking'])
        try:
            context=browser.new_context(offline=True);requests=[]
            context.route('**/*',lambda route:(requests.append(route.request.url),route.abort()))
            page=context.new_page()
            for script in [ROOT/'BriefReady_MVP/static/clarification.js',ROOT/'BriefReady_MVP/tests/fixtures/round2_rebuild_reference.js']:
                page.add_script_tag(content=script.read_text(encoding='utf-8'))
            page.add_script_tag(content=rebuild)
            page.add_script_tag(content=(HERE/'simulate.js').read_text(encoding='utf-8'))
            results=[]
            for case in cases:
                payload={**case,'analysis':backend.build_analysis(case['message'],use_ai=False)}
                results.append(page.evaluate('c=>evaluateCase(c)',payload))
            if requests:raise AssertionError('Unexpected network attempt')
        finally:browser.close()
    summaries={split:summarise([c for c in results if c['split']==split]) for split in ['development','held_out'] if any(c['split']==split for c in results)}
    data={'schema':1,'product_freeze_commit':manifest['product_freeze_commit'],'manifest_sha256':digest(HERE/'manifest.json'),
      'runner_sha256':digest(Path(__file__)),'harness_sha256':digest(HERE/'simulate.js'),'provider_calls':0,'network_requests':0,'summary':summaries,'cases':results}
    if manifest.get('_revision'):data['revision']=manifest['_revision']
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/'results.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (args.output_dir/'RESULTS.md').write_text(report(data),encoding='utf-8')
    if default_output and manifest.get('_revision'):(HERE/'RESULTS.md').write_text(report(data),encoding='utf-8')
    print(json.dumps(summaries,indent=2))


if __name__=='__main__':main()

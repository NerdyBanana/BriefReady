"""Explicit live probe; prints sanitized metadata only, never keys/provider bodies."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import build_analysis

text = 'Build a website with a contact form. Online payments are not included.'
result = build_analysis(text, use_ai=True)
summary = {
    'mode': result['mode'],
    'ai': result['ai'],
    'source_evidence_valid': all(r['quote'] in text for r in result['requirements'] if r['quote']),
    'excluded_payment_preserved': any(r['key'] == 'payment' and r['excluded'] for r in result['requirements']),
}
print(json.dumps(summary, indent=2))

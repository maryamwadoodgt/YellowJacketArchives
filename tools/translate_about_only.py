#!/usr/bin/env python3
import os
import time
import polib
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LOCALE_DIR = os.path.join(ROOT, 'locale')
API_URL = 'https://libretranslate.com/translate'

# locales to process (all folder names except 'es' which already has done translations)
SKIP = {'es'}

# Full msgids as found in templates
ABOUT_MSGIDS = [
    "Georgia Tech’s premier digital library designed exclusively for students. Dive into a rich collection\n           of academic texts, literary classics, research materials, and niche publications that span disciplines and interests.",
    "Explore thousands of titles with ease, from foundational textbooks to rare scholarly works. Whether you're \n          brushing up for exams or diving deep into a passion project, our platform makes it simple to browse, access, and \n          read books instantly.",
    "Enjoy seamless access across your favorite devices — laptop, tablet, or smartphone — and let our smart search and \n          personalized recommendations guide your next great read. At Yellow Jacket Archives, learning is always just a click away.",
    "Yellow Jackets Archives",
]

# Map locale folder names to LibreTranslate targets
LANG_MAP = {
    'de': 'de',
    'fr': 'fr',
    'hi': 'hi',
    'ja': 'ja',
    'pt': 'pt',
    'zh_Hans': 'zh',
}


def translate_text(text, target):
    attempts = 0
    while attempts < 6:
        try:
            resp = requests.post(API_URL, json={'q': text, 'source': 'en', 'target': target, 'format': 'text'}, timeout=20)
            resp.raise_for_status()
            data = resp.json()
            return data.get('translatedText') or data.get('translated')
        except requests.HTTPError as e:
            code = getattr(e.response, 'status_code', None)
            if code in (429, 503):
                wait = (2 ** attempts)
                print(f"Rate limited (status {code}). Retrying in {wait}s...")
                time.sleep(wait)
                attempts += 1
                continue
            print('HTTP error:', e)
            return None
        except Exception as e:
            print('Error calling translate API:', e)
            return None
    print('Failed after retries')
    return None


def process_po(po_path, target):
    po = polib.pofile(po_path)
    changed = False
    for entry in po:
        if not entry.msgid.strip() or entry.msgstr.strip():
            continue
        # Check if this entry is one of the about strings or site title
        for about in ABOUT_MSGIDS:
            # Compare normalized whitespace
            if ' '.join(entry.msgid.split()) == ' '.join(about.split()):
                print('Translating entry:', entry.msgid[:60])
                translated = translate_text(entry.msgid, target)
                if translated:
                    entry.msgstr = translated
                    changed = True
                    print(' ->', translated[:60])
                else:
                    print(' -> translation failed')
                break
    if changed:
        po.save()
        print('Saved:', po_path)
    else:
        print('No changes needed for', po_path)


def main():
    locales = [d for d in os.listdir(LOCALE_DIR) if os.path.isdir(os.path.join(LOCALE_DIR, d))]
    for loc in locales:
        if loc in SKIP:
            print('Skipping', loc)
            continue
        target = LANG_MAP.get(loc)
        if not target:
            print('No mapping for', loc, '- skipping')
            continue
        po_path = os.path.join(LOCALE_DIR, loc, 'LC_MESSAGES', 'django.po')
        if not os.path.exists(po_path):
            print('Missing .po for', loc)
            continue
        process_po(po_path, target)

if __name__ == '__main__':
    main()

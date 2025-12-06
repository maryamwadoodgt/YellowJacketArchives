#!/usr/bin/env python3
import os
import time
import polib
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LOCALE_DIR = os.path.join(ROOT, 'locale')

# Map Django locale directory names to LibreTranslate target codes
LANG_MAP = {
    'de': 'de',
    'fr': 'fr',
    'hi': 'hi',
    'ja': 'ja',
    'pt': 'pt',
    'zh_Hans': 'zh',
    'es': 'es'
}

API_URL = 'https://libretranslate.com/translate'

def translate(text, target):
    try:
        resp = requests.post(API_URL, json={
            'q': text,
            'source': 'en',
            'target': target,
            'format': 'text'
        }, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        # LibreTranslate returns 'translatedText' or sometimes 'translated'
        return data.get('translatedText') or data.get('translated')
    except Exception as e:
        print('Translation failed:', e)
        return None


def process_locale(locale_name):
    if locale_name not in LANG_MAP:
        print(f"Skipping unsupported locale folder: {locale_name}")
        return
    target = LANG_MAP[locale_name]
    po_path = os.path.join(LOCALE_DIR, locale_name, 'LC_MESSAGES', 'django.po')
    if not os.path.isfile(po_path):
        print(f"No .po file for {locale_name} at {po_path}")
        return
    print(f"Processing {po_path} -> target {target}")
    po = polib.pofile(po_path)
    changed = False
    for entry in po:
        # Skip metadata and already translated
        if not entry.msgid or entry.msgstr.strip():
            continue
        # Avoid translating empty msgid or plural marker
        text = entry.msgid.strip()
        if not text:
            continue
        print(f"Translating ({locale_name}): {text[:60]}...")
        translated = translate(text, target)
        if translated:
            entry.msgstr = translated
            changed = True
            print(f" -> {translated[:60]}...")
            time.sleep(1)  # be gentle to API
        else:
            print(" -> translation failed, leaving empty")
    if changed:
        po.save()
        print(f"Saved translations to {po_path}")
    else:
        print(f"No changes for {locale_name}")


def main():
    locales = [d for d in os.listdir(LOCALE_DIR) if os.path.isdir(os.path.join(LOCALE_DIR, d))]
    # Process all locales except 'en' (no folder) and optionally skip 'es' if already done
    for loc in locales:
        # Skip English (not present) and skip any locales you don't want
        if loc == 'en':
            continue
        process_locale(loc)

if __name__ == '__main__':
    main()

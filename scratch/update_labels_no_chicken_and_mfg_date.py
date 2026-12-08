import os
import re
import shutil

EXTS = ('.html', '.htm', '.js', '.json', '.css', '.txt')

public_labels = r'c:\Users\master\monsmecta_landing\public\assets\labels'
dist_labels = r'c:\Users\master\monsmecta_landing\dist\assets\labels'
desktop_labels = r'C:\Users\master\Desktop\몬스멕타_100ml_인쇄용_110x75mm'
db_files = [
    r'c:\Users\master\monsmecta_landing\full_lineup_db.json',
    r'c:\Users\master\monsmecta_landing\lineup_db_clean.json',
]

# Regex patterns for 제조일자
pat1 = re.compile(
    r'(<span class="lbl">제조일자\s*:</span>\s*<span class="val">)(?:20\d{2}\.\s*\d{1,2}\.\s*\d{1,2}\.?|별도표기)(</span>)',
    re.DOTALL,
)
pat2 = re.compile(
    r'(<b>제조일자\s*:?</b>\s*)(?:20\d{2}\.\s*\d{1,2}\.\s*\d{1,2}\.?|별도표기)'
)
pat3 = re.compile(
    r'(제조일자\s*:\s*)(?:20\d{2}\.\s*\d{1,2}\.\s*\d{1,2}\.?|별도표기)'
)


def gather_files():
    paths = list(db_files)
    for root in (public_labels, desktop_labels):
        if not os.path.exists(root):
            print(f'[WARN] Missing directory: {root}')
            continue
        for dp, _, fns in os.walk(root):
            for fn in fns:
                if fn.lower().endswith(EXTS):
                    paths.append(os.path.join(dp, fn))
    return paths


def main():
    paths = gather_files()
    chicken_changed = 0
    date_changed = 0
    total_modified = 0

    for p in paths:
        if not os.path.exists(p):
            print(f'[WARN] Missing file: {p}')
            continue
        try:
            with open(p, 'r', encoding='utf-8') as f:
                orig = f.read()
        except Exception as e:
            print(f'[ERROR] Read failed for {p}: {e}')
            continue

        updated = orig

        # 1. Remove 치킨향
        if ', 치킨향,' in updated:
            updated = updated.replace(', 치킨향,', ',')
            chicken_changed += 1

        # 2. Update 제조일자 to 2026.12.15
        after_date = pat1.sub(r'\g<1>2026.12.15\g<2>', updated)
        after_date = pat2.sub(r'\g<1>2026.12.15', after_date)
        after_date = pat3.sub(r'\g<1>2026.12.15', after_date)

        if after_date != updated:
            date_changed += 1
        updated = after_date

        if updated != orig:
            with open(p, 'w', encoding='utf-8', newline='') as f:
                f.write(updated)
            total_modified += 1

    print(f'Processed {len(paths)} files.')
    print(f'Files with 치킨향 removed: {chicken_changed}')
    print(f'Files with 제조일자 updated: {date_changed}')
    print(f'Total files written: {total_modified}')

    # Step 2: Sync public/assets/labels/ -> dist/assets/labels/
    synced = 0
    if os.path.exists(dist_labels):
        for dp, _, fns in os.walk(public_labels):
            rel_dir = os.path.relpath(dp, public_labels)
            target_dir = os.path.join(dist_labels, rel_dir) if rel_dir != '.' else dist_labels
            os.makedirs(target_dir, exist_ok=True)
            for fn in fns:
                if fn.lower().endswith(EXTS):
                    src_f = os.path.join(dp, fn)
                    dst_f = os.path.join(target_dir, fn)
                    shutil.copy2(src_f, dst_f)
                    synced += 1
        print(f'Synced {synced} files from public/assets/labels to dist/assets/labels.')
    else:
        print(f'[WARN] dist/assets/labels not found: {dist_labels}')

    # Step 3: Programmatic verification across all Target Scope + dist/assets/labels/
    verify_paths = gather_files()
    if os.path.exists(dist_labels):
        for dp, _, fns in os.walk(dist_labels):
            for fn in fns:
                if fn.lower().endswith(EXTS):
                    verify_paths.append(os.path.join(dp, fn))

    rem_chicken = []
    double_commas = []
    unique_mfg_lines = set()
    bad_mfg_lines = []

    old_date_tokens = ['2026. 12. 1.', '2026. 11. 13.', '2026. 10. 20.', '2026.11.13', '2026.11.20', '별도표기']

    for p in verify_paths:
        if not os.path.exists(p):
            continue
        try:
            with open(p, 'r', encoding='utf-8') as f:
                text = f.read()
        except UnicodeDecodeError:
            with open(p, 'r', encoding='utf-16', errors='ignore') as f:
                text = f.read()

        if '치킨향' in text:
            rem_chicken.append(p)

        lines = text.splitlines()
        for idx, line in enumerate(lines, 1):
            stripped = line.strip()
            if ('원료' in line or '정제수' in line) and (', ,' in line or ',,' in line):
                double_commas.append((p, idx, stripped))
            if '제조일자' in line and not stripped.startswith('/*'):
                unique_mfg_lines.add(stripped)
                # Check if multiline lbl only line
                if stripped == '<span class="lbl">제조일자 :</span>':
                    next_line = lines[idx].strip() if idx < len(lines) else ''
                    combined = stripped + ' ' + next_line
                    unique_mfg_lines.add(combined)
                    if '2026.12.15' not in combined or any(tok in combined for tok in old_date_tokens):
                        bad_mfg_lines.append((p, idx, combined))
                else:
                    if '2026.12.15' not in stripped or any(tok in stripped for tok in old_date_tokens):
                        bad_mfg_lines.append((p, idx, stripped))

    print('\n=== Verification Summary ===')
    print(f'Remaining 치킨향 files: {len(rem_chicken)}')
    if rem_chicken:
        for r in rem_chicken[:10]:
            print('  ', r)
    print(f'Double commas on 원료/정제수 lines: {len(double_commas)}')
    if double_commas:
        for d in double_commas[:10]:
            print('  ', d)
    print(f'Bad 제조일자 lines: {len(bad_mfg_lines)}')
    if bad_mfg_lines:
        for b in bad_mfg_lines[:10]:
            print('  ', b)
    print(f'Unique 제조일자 lines ({len(unique_mfg_lines)}):')
    for u in sorted(unique_mfg_lines):
        print('  ', u)


if __name__ == '__main__':
    main()

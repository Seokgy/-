import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile


def main():
    parser = argparse.ArgumentParser(description='로컬 재현용 ZIP에서 선택 설문 응답과 해부 배경을 복원합니다.')
    parser.add_argument('local_zip', type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    manifest = json.loads((root / 'LOCAL_INPUTS_SHA256.json').read_text(encoding='utf-8'))

    pending = {}
    with ZipFile(args.local_zip) as archive:
        for name, expected in manifest.items():
            path = root / name
            data = archive.read('Reward-EDA/' + name)
            if hashlib.sha256(data).hexdigest() != expected:
                parser.error(f'SHA-256 불일치 {name}')
            if path.exists():
                if path.read_bytes() != data:
                    parser.error(f'내용이 다른 기존 파일을 확인하세요. {name}')
                continue
            pending[path] = data

    for path, data in pending.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        print(path.relative_to(root).as_posix())
    print(f'복원한 파일 {len(pending)}개')


if __name__ == '__main__':
    main()

# [ zrfisaac ]

# [ about ]
# - author : Isaac Caires Santana
# . - email : zrfisaac@gmail.com
# . - site : zrfisaac.github.io
# - version : zrfisaac.python.png-fix : 26.12.7.3

# [ python ]

import argparse
from pathlib import Path
import shutil
import subprocess
import sys


def _magick():
	return shutil.which("magick") or shutil.which("magick.exe")


def _files(_path):
	for _file in sorted(_path.rglob("*.png")):
		if _file.name == "_.png" or any(_.startswith(".") for _ in _file.parts):
			continue
		yield _file


def _fix(_file, _magick, _dry_run):
	_temp = _file.with_name("_.png")
	if _temp.exists():
		print(f"# . - skip : {_file} ( _.png já existe )", file=sys.stderr)
		return 1
	if _dry_run:
		print(f"# . - png : {_file}", flush=True)
		return 0
	try:
		_file.rename(_temp)
		_result = subprocess.run(
			[
				_magick, str(_temp), "-strip",
				"-define", "png:compression-level=9",
				f"PNG:{_file}",
			],
			stdout=subprocess.PIPE, stderr=subprocess.PIPE,
			encoding="utf-8", errors="replace",
		)
		if _result.returncode:
			_file.unlink(missing_ok=True)
			_temp.rename(_file)
			print(f"# . - error : {_result.stderr.strip()}", file=sys.stderr)
			return 1
		_temp.unlink()
		print(f"# . - png : {_file}", flush=True)
		return 0
	except OSError as _:
		if _temp.is_file() and not _file.exists():
			_temp.rename(_file)
		print(f"# . - error : {_}", file=sys.stderr)
		return 1


def _main():
	_args = argparse.ArgumentParser(description="# . - png-fix")
	_args.add_argument("--dry-run", action="store_true", help="mostrar sem converter")
	_args = _args.parse_args()
	_path = Path(__file__).resolve().parent.parent
	_magick_path = _magick()
	if not _magick_path:
		print("# . - error : ImageMagick (magick) não encontrado", file=sys.stderr)
		return 1
	print(f"# - : {_path}", flush=True)
	_error = 0
	for _file in _files(_path):
		_error |= _fix(_file, _magick_path, _args.dry_run)
	print("# . - end", flush=True)
	return _error


if __name__ == "__main__":
	sys.exit(_main())

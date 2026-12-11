from __future__ import annotations

import argparse
import copy
import hashlib
import shutil
import zipfile
from pathlib import Path, PurePosixPath


def _safe_member(name: str) -> None:
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Unsafe ZIP member: {name}")


def _rename_member(name: str, source_root: str, stable_root: str) -> str:
    source_root = source_root.rstrip("/")
    stable_root = stable_root.rstrip("/")
    for prefix in ("", "__MACOSX/"):
        old = prefix + source_root
        new = prefix + stable_root
        if name == old:
            return new
        if name.startswith(old + "/"):
            return new + name[len(old):]
    return name


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _written_external_attr(external_attr: int) -> int:
    # zipfile normalizes a zero external_attr to the default writable-file
    # mode when writing. This does not change payload bytes or symlink metadata.
    return external_attr or (0o600 << 16)


def repack_portable_zip(source: Path, output: Path, source_root: str, stable_root: str) -> bool:
    source = Path(source)
    output = Path(output)
    source_root = source_root.strip("/")
    stable_root = stable_root.strip("/")
    if not source_root or not stable_root or source_root == stable_root:
        raise ValueError("Source and stable roots must be distinct non-empty names")

    with zipfile.ZipFile(source, "r") as src:
        infos = src.infolist()
        if not infos:
            raise ValueError("Portable ZIP is empty")
        for info in infos:
            _safe_member(info.filename)

        normal_names = [
            info.filename
            for info in infos
            if info.filename and not info.filename.startswith("__MACOSX/")
        ]
        source_prefix = source_root + "/"
        stable_prefix = stable_root + "/"
        has_source = any(name == source_root or name.startswith(source_prefix) for name in normal_names)
        has_stable = any(name == stable_root or name.startswith(stable_prefix) for name in normal_names)

        if has_source and has_stable:
            raise ValueError("ZIP contains both candidate and stable roots")
        if not has_source and not has_stable:
            roots = sorted(
                {PurePosixPath(name).parts[0] for name in normal_names if PurePosixPath(name).parts}
            )
            raise ValueError(f"Expected portable root not found; got: {roots}")

        if has_stable:
            output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, output)
            return False

        unrelated = [
            name
            for name in normal_names
            if not (name == source_root or name.startswith(source_prefix))
        ]
        if unrelated:
            raise ValueError(f"Unexpected entries outside portable root: {unrelated[:5]}")

        output.parent.mkdir(parents=True, exist_ok=True)
        expected = {}
        seen = set()
        with zipfile.ZipFile(output, "w", allowZip64=True) as dst:
            dst.comment = src.comment
            for info in infos:
                new_name = _rename_member(info.filename, source_root, stable_root)
                if new_name in seen:
                    raise ValueError(f"ZIP member collision after rename: {new_name}")
                seen.add(new_name)

                cloned = copy.copy(info)
                cloned.filename = new_name
                data = src.read(info.filename)
                dst.writestr(cloned, data)

                if not info.is_dir():
                    expected[new_name] = (
                        _sha(data),
                        _written_external_attr(info.external_attr),
                        info.create_system,
                    )

    with zipfile.ZipFile(output, "r") as check:
        names = check.namelist()
        if any(name == source_root or name.startswith(source_prefix) for name in names):
            raise ValueError("Candidate root still present after repack")
        if not any(name == stable_root or name.startswith(stable_prefix) for name in names):
            raise ValueError("Stable root missing after repack")
        for info in check.infolist():
            if info.is_dir():
                continue
            digest, external_attr, create_system = expected[info.filename]
            if _sha(check.read(info.filename)) != digest:
                raise ValueError(f"Payload changed during repack: {info.filename}")
            if info.external_attr != external_attr or info.create_system != create_system:
                raise ValueError(f"ZIP metadata changed during repack: {info.filename}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Rename only the top-level portable bundle folder in a Stable ZIP."
    )
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--from-root", required=True, dest="source_root")
    parser.add_argument("--to-root", required=True, dest="stable_root")
    args = parser.parse_args()

    changed = repack_portable_zip(
        args.source,
        args.output,
        args.source_root,
        args.stable_root,
    )
    print("repacked" if changed else "already-clean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

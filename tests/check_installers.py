"""Build and validate a standalone, harmless GreyScript fixture in both modes."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile


LIMIT = 80_000
QUOTED = r'"(?:[^"]|"")*"'
SEPARATOR = r'\+(?:char\((?:10|13)\)\+)?'
EXPRESSION = rf'{QUOTED}(?:{SEPARATOR}{QUOTED})*'
WRITE = re.compile(rf';m\(({QUOTED}),({EXPRESSION}),([01])\)')
PATH_HEADER = re.compile(r'^BUILD_DESTINATION="/root";BUILD_RESOURCE_DESTINATION="(/root/[^"]+)";')
TOKEN = re.compile(rf'{QUOTED}|char\((10|13)\)')


def create_fixture(source):
    source.mkdir()
    (source / "main.src").write_text(
        'import_code("./theme.src")\n'
        'import_code("./alpha.src")\n'
        'import_code("./beta.src")\n'
        'if theme["title"] != "" and jsonDocument != "" and alpha.len == beta.len then print("fixture-ok")\n',
        encoding="utf-8",
    )
    (source / "theme.src").write_text(
        'import_code("./config.src")\n'
        'theme = {"title": "Atelier 🎨\nDeuxième ligne ¶", "accent": "#55aa77"}\n',
        encoding="utf-8",
    )
    (source / "config.src").write_text(
        'jsonDocument = "{\n  ""theme"": ""papier"",\n  ""enabled"": true\n}"\n',
        encoding="utf-8",
    )
    for name in ("alpha", "beta"):
        statements = [f"{name} = []"]
        for index in range(120):
            text = f'{name}-{index:03d} ' + 'é🎨 données ""citées"" ' * 45
            statements.append(f'{name}.push("{text}")')
        (source / f"{name}.src").write_text("\n".join(statements) + "\n", encoding="utf-8")


def evaluate_text(expression):
    parts = []
    for token in TOKEN.finditer(expression):
        if token[1]:
            parts.append(chr(int(token[1])))
        else:
            parts.append(token[0][1:-1].replace('""', '"'))
    return "".join(parts)


def verify_installers(output):
    files = {}
    lengths = []
    installers = sorted(output.glob("installer*.src"), key=lambda path: int(path.stem[9:]))
    assert len(installers) > 1, "The fixture must exercise splitting"
    assert max(path.stat().st_size for path in installers) > LIMIT, "Expected UTF-8/UTF-16 size difference"
    for index, installer in enumerate(installers):
        assert installer.name == f"installer{index}.src"
        script = installer.read_bytes().decode("utf-8")
        lengths.append(len(script.encode("utf-16-le")) // 2)
        assert lengths[-1] <= LIMIT, f"{installer.name} exceeds {LIMIT} UTF-16 units"
        header = PATH_HEADER.match(script)
        assert header and ";BUILD_AUTO_COMPILE=1;" in script
        matches = list(WRITE.finditer(script))
        assert matches and len(matches) == script.count(";m("), "Unrecognized installer write"
        for match in matches:
            path, data, flag = match.groups()
            path = evaluate_text(path)
            destination = header[1] + "/"
            assert path.startswith(destination)
            name = path.removeprefix(destination)
            assert (name not in files) == (flag == "1"), f"Unexpected write flag for {path}"
            files.setdefault(name, bytearray()).extend(evaluate_text(data).encode("utf-8"))
        if index == len(installers) - 1:
            assert re.search(r'build\(myShell,[^;]*,\s*1\)', script), "Allow Import was not emitted"

    expected = {
        file.relative_to(output).as_posix(): file.read_bytes()
        for file in output.rglob("*.src")
        if file not in installers
    }
    assert expected.keys() == files.keys(), "Different file names after reconstruction"
    for name, content in expected.items():
        assert content == files[name], f"Different bytes after reconstruction: {name}"
    assert len(expected) == 5
    return lengths, len(expected), sum(map(len, expected.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("greybel", help="Path to Greybel-RS CLI")
    args = parser.parse_args()
    env = {**os.environ, "GREYBEL_NO_UPDATE_CHECK": "1"}
    with tempfile.TemporaryDirectory(prefix="greybel-installer-fixture-") as directory:
        root = Path(directory)
        source = root / "source"
        create_fixture(source)
        for mode, flags in (("Default", []), ("Uglify", ["--uglify"])):
            output = root / mode
            subprocess.run(
                [
                    args.greybel, "build", str(source / "main.src"), str(output), *flags,
                    "--disable-build-folder", "--installer", "--max-chars", str(LIMIT),
                    "--multiline-strings", "replace", "--auto-compile", "--allow-import",
                    "--ingame-directory", "/root/",
                ],
                check=True, env=env, timeout=60,
            )
            lengths, file_count, size = verify_installers(output)
            print(f"{mode}: {lengths} UTF-16, {file_count} fichiers identiques, {size} octets", flush=True)


if __name__ == "__main__":
    main()

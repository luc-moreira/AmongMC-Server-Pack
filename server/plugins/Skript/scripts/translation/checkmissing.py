import argparse
import re
import sys
from pathlib import Path

folder = Path(__file__).parent
scripts_root = folder.parent

# ---------------------------------------------------------------------------
# Usage
#   python checkmissing.py                   -> asks the questions below (when run in a terminal)
#   python checkmissing.py --lang fr         -> checks only fr.sk
#   python checkmissing.py --no-comments     -> no reference translations in the output file
#   python checkmissing.py --strict          -> exit code 1 if anything is wrong (use it in CI)
#
# Besides the missing translations of each language, it also checks the CODE:
# every getTr("literal.id") used in the scripts must be registered in en or ptbr.
# (IDs built at runtime, like getTr("taskname.%{_id}%"), cannot be checked and are skipped.)
# ---------------------------------------------------------------------------

parser = argparse.ArgumentParser(description="Checks missing translations and translation IDs used in the code.")
parser.add_argument("--lang", help="language code to check (e.g. en, ptbr). Default: all")
parser.add_argument("--no-comments", action="store_true", help="do not include reference translations as comments")
parser.add_argument("--strict", action="store_true", help="exit with code 1 if any problem is found")
args = parser.parse_args()

# Without any argument, in a terminal: keep the old interactive behavior
if len(sys.argv) == 1 and sys.stdin.isatty():
    select = input(
        "Type the language to check (e.g., en, ptbr) or press enter to check all: "
    ).strip().lower()
    comment = input(
        "Do you want to include comments with reference translations? (Y/n): "
    ).strip().lower() != "n"
else:
    select = (args.lang or "").strip().lower()
    comment = not args.no_comments

# Todos os .sk, exceto translate.sk
files = [
    file for file in folder.glob("*.sk")
    if file.name.lower() != "translate.sk"
]

# ID -> {idioma: tradução}
translations = {}

# Arquivo -> conjunto de IDs
ids_by_file = {}

# IDs que existem em en ou ptbr
reference_ids = set()

pattern = re.compile(
    r'registerTranslation\(\s*"[^"]+"\s*,\s*"([^"]+)"\s*,\s*"([^"]*)"'
)

# Lê todos os arquivos
for file in files:
    language = file.stem
    content = file.read_text(encoding="utf-8")

    ids = set()

    for translation_id, translation_text in pattern.findall(content):
        ids.add(translation_id)

        if translation_id not in translations:
            translations[translation_id] = {}

        translations[translation_id][language] = translation_text

        # Somente en e ptbr definem quais IDs deveriam existir
        if language in ("en", "ptbr"):
            reference_ids.add(translation_id)

    ids_by_file[file.name] = ids


def get_reference_translation(translation_id, current_language):
    """
    Procura uma tradução de referência.

    Ordem:
    1. en
    2. ptbr

    O próprio idioma nunca é usado como referência.
    """

    available = translations.get(translation_id, {})

    if current_language != "en" and "en" in available:
        return "en", available["en"]

    if current_language != "ptbr" and "ptbr" in available:
        return "ptbr", available["ptbr"]

    return None, None


# Gera o resultado
output = []
problems = 0

# Define quais arquivos serão verificados
if select:
    selected_files = [
        file for file in files
        if file.stem.lower() == select
    ]

    if not selected_files:
        output.append(f"WARNING: Language '{select}' was not found.")
        problems += 1
else:
    selected_files = sorted(
        files,
        key=lambda f: f.name.lower()
    )


for file in selected_files:
    language = file.stem
    ids = ids_by_file[file.name]

    # IDs que deveriam existir, mas estão faltando
    missing = sorted(reference_ids - ids)

    # IDs que existem no idioma, mas não existem em en ou ptbr
    unknown = sorted(ids - reference_ids)

    problems += len(missing) + len(unknown)

    output.append(f"===== {file.name} =====")

    # Avisos sobre IDs desconhecidos
    if unknown:
        output.append(
            "WARNING: The following IDs exist in this language "
            "but do not exist in en or ptbr:"
        )

        for translation_id in unknown:
            output.append(
                f'    {translation_id}'
            )

        output.append("")

    # Traduções faltantes
    if not missing:
        output.append("No missing translations found.")
    else:
        for translation_id in missing:

            if comment:
                reference_language, reference_text = get_reference_translation(
                    translation_id,
                    language
                )

                if reference_language is not None:
                    output.append(
                        f'\n# [{reference_language}] {reference_text}'
                    )

            output.append(
                f'    registerTranslation("{language}", "{translation_id}", "")'
            )

    output.append("")


# Salva o resultado
if select:
    output_file = folder / f"missing_translations_{select}.txt"
else:
    output_file = folder / "missing_translations.txt"

output_file.write_text(
    "\n".join(output),
    encoding="utf-8"
)


# ---------------------------------------------------------------------------
# Code check: getTr("literal") used in the scripts but not registered anywhere
# ---------------------------------------------------------------------------
get_tr_pattern = re.compile(r'getTr\(\s*"([^"]+)"')
reference_lower = {translation_id.lower() for translation_id in reference_ids}

used_but_unregistered = {}

for script in sorted(scripts_root.rglob("*.sk")):
    # translation files only register IDs, they don't use them
    if folder in script.parents:
        continue

    text = script.read_text(encoding="utf-8")

    for line_number, line in enumerate(text.splitlines(), start=1):
        for translation_id in get_tr_pattern.findall(line):
            # Dynamic IDs (built at runtime) can't be checked
            if "%" in translation_id or "{" in translation_id:
                continue

            if translation_id.lower() not in reference_lower:
                relative = script.relative_to(scripts_root)
                used_but_unregistered.setdefault(translation_id, []).append(
                    f"{relative}:{line_number}"
                )

problems += len(used_but_unregistered)

print(f"Files Checked: {len(selected_files)}")
print(f"Reference IDs (en + ptbr): {len(reference_ids)}")
print(f"Result saved to: {output_file}")

if used_but_unregistered:
    print("")
    print("ERROR: IDs used in the code (getTr) but not registered in en or ptbr:")
    for translation_id, places in sorted(used_but_unregistered.items()):
        print(f"    {translation_id}  ({', '.join(places[:3])}{'...' if len(places) > 3 else ''})")
else:
    print("Code check: every getTr ID used in the scripts is registered.")

if args.strict and problems:
    print(f"\nFAILED: {problems} problem(s) found.")
    sys.exit(1)

"""Библиотека шаблонов промптов: просмотр, сборка и тестирование.

Примеры:
    python promptlib.py list
    python promptlib.py show doc_info
    python promptlib.py render doc_info examples/example_laser_maze/params.yaml
    python promptlib.py render doc_info examples/example_laser_maze/params.yaml -o prompt.txt
    python promptlib.py render-all examples/example_laser_maze/params.yaml examples/example_laser_maze/prompts
    python promptlib.py test --report tests/RESULTS.md
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = re.compile(r"\{([A-Z][A-Z0-9_]*)\}")
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")


class TemplateError(Exception):
    """Ошибка шаблона или параметров."""


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def registry():
    return load_yaml(ROOT / "registry.yaml")


def list_templates():
    return registry()["templates"]


def load_template(template_id):
    for entry in list_templates():
        if entry["id"] == template_id:
            template = load_yaml(ROOT / entry["path"])
            if template["version"] != entry["version"]:
                raise TemplateError(
                    f"{template_id}: версия в реестре {entry['version']} "
                    f"не совпадает с версией шаблона {template['version']}")
            return template
    raise TemplateError(f"Шаблон {template_id} не найден в registry.yaml")


def validate(param, value):
    """Проверяет значение по type, options, format и constraints."""
    name, kind = param["name"], param.get("type", "string")
    rules = param.get("constraints", {})

    if kind == "list":
        if not isinstance(value, list):
            raise TemplateError(f"{name}: ожидается список")
        if len(value) < rules.get("min_items", 0):
            raise TemplateError(f"{name}: нужно не меньше {rules['min_items']} элементов")
        for item in value:
            if not isinstance(item, str):
                raise TemplateError(f"{name}: элемент {item!r} не строка (заключите его в кавычки)")
        return
    if kind == "integer":
        if not isinstance(value, int) or isinstance(value, bool):
            raise TemplateError(f"{name}: ожидается целое число")
        if not rules.get("min", value) <= value <= rules.get("max", value):
            raise TemplateError(f"{name}: значение вне диапазона {rules.get('min')}–{rules.get('max')}")
        return
    if kind == "boolean":
        if not isinstance(value, bool):
            raise TemplateError(f"{name}: ожидается true/false")
        return

    value = str(value)
    if kind == "enum" and value not in [str(o) for o in param["options"]]:
        raise TemplateError(f"{name}: допустимые значения {param['options']}")
    if "format" in param and not re.fullmatch(param["format"], value):
        raise TemplateError(f"{name}: значение {value!r} не соответствует формату {param['format']}")
    if len(value) < rules.get("min_length", 0):
        raise TemplateError(f"{name}: длина меньше {rules['min_length']}")
    if len(value) > rules.get("max_length", len(value)):
        raise TemplateError(f"{name}: длина больше {rules['max_length']}")


def to_text(value):
    if isinstance(value, list):
        return "\n".join(f"- {item}" for item in value) if value else "[нет данных]"
    return str(value).strip()


def render(template_id, params):
    """Собирает готовый промпт из шаблона и словаря параметров."""
    template = load_template(template_id)
    values = {}
    for param in template["params"]:
        name = param["name"]
        value = params.get(name, param.get("default"))
        if value is None or value == "":
            if param.get("required"):
                raise TemplateError(f"{template_id}: не задан обязательный параметр {name}")
            value = ""
        else:
            validate(param, value)
        values[name] = to_text(value)

    content = template["template"]["content"]
    unknown = set(PLACEHOLDER.findall(content)) - values.keys()
    if unknown:
        raise TemplateError(f"{template_id}: плейсхолдеры без описания в params: {sorted(unknown)}")
    return PLACEHOLDER.sub(lambda m: values[m.group(1)], content).rstrip() + "\n"


def render_file(template_id, params_path):
    return render(template_id, load_yaml(params_path))


# ---------- тестирование ----------

def check_output(text, expect):
    """Возвращает метрики качества ответа модели по тестовому сценарию."""
    lines = {line.strip() for line in text.splitlines()}
    low = text.casefold()  # содержимое сверяется без учёта регистра
    headings = expect.get("headings", [])
    must = expect.get("must_contain", [])
    must_not = expect.get("must_not_contain", [])
    blocks = re.findall(r"^```(\w*)", text, re.M)[0::2]  # открывающие ограждения
    need_blocks = list(expect.get("code_blocks", []))
    words = len(re.findall(r"\w+", text))

    format_ok = sum(h in lines for h in headings)
    blocks_ok = all(blocks.count(lang) >= need_blocks.count(lang) for lang in set(need_blocks))
    counts_ok = all(text.count(s) == n for s, n in expect.get("count", {}).items())
    return {
        "format": (format_ok, len(headings), blocks_ok and counts_ok),
        "coverage": (sum(s.casefold() in low for s in must), len(must)),
        "hallucinations": [s for s in must_not if s.casefold() in low],
        "words": (words, expect.get("max_words")),
    }


def run_tests(test_dir):
    rows = []
    for test_path in sorted(Path(test_dir).glob("test_*.yaml")):
        spec = load_yaml(test_path)
        template = load_template(spec["template"])
        if template["version"] != spec["template_version"]:
            rows.append((spec["template"], "-", "нет", f"тест для версии {spec['template_version']}",
                         "", "", "", "", "FAIL"))
            continue
        for case in spec["cases"]:
            params_path = (test_path.parent / case["params_file"]).resolve()
            try:
                prompt = render_file(spec["template"], params_path)
                left = PLACEHOLDER.findall(prompt)
                subst = "да" if not left else f"нет: {left}"
            except TemplateError as e:
                rows.append((spec["template"], case["name"], "нет", str(e), "", "", "", "", "FAIL"))
                continue
            out_path = (test_path.parent / case.get("output_file", "")).resolve()
            if not case.get("output_file") or not out_path.is_file():
                rows.append((spec["template"], case["name"], subst, "нет ответа", "", "", "", "", "-"))
                continue
            m = check_output(out_path.read_text(encoding="utf-8"), case["expect"])
            (f_ok, f_all, extra_ok), (c_ok, c_all) = m["format"], m["coverage"]
            words, max_words = m["words"]
            passed = (subst == "да" and f_ok == f_all and extra_ok and c_ok == c_all
                      and not m["hallucinations"] and (max_words is None or words <= max_words))
            rows.append((
                spec["template"], case["name"], subst,
                (f"{f_ok}/{f_all}" if f_all else "-") + ("" if extra_ok else ", блоки ✗"),
                f"{c_ok}/{c_all} ({100 * c_ok // max(c_all, 1)}%)",
                ", ".join(m["hallucinations"]) or "0",
                f"{words}/{max_words}",
                out_path.relative_to(ROOT).as_posix(),
                "PASS" if passed else "FAIL",
            ))
    return rows


def report(rows):
    head = ("| Шаблон | Сценарий | Подстановка | Формат (заголовки) | Полнота | "
            "Галлюцинации | Объём, слов | Ответ | Итог |")
    lines = [head, "|" + "---|" * 9]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    total = sum(r[-1] == "PASS" for r in rows)
    lines.append(f"\nПройдено: {total} из {len(rows)}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Библиотека шаблонов промптов")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="список шаблонов")
    p = sub.add_parser("show", help="параметры шаблона")
    p.add_argument("template_id")
    p = sub.add_parser("render", help="собрать промпт")
    p.add_argument("template_id")
    p.add_argument("params")
    p.add_argument("-o", "--output")
    p = sub.add_parser("render-all", help="собрать промпты всех шаблонов")
    p.add_argument("params")
    p.add_argument("out_dir")
    p = sub.add_parser("test", help="прогнать тестовые сценарии")
    p.add_argument("--dir", default=str(ROOT / "tests"))
    p.add_argument("--report")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "list":
            lib = registry()["library"]
            print(f"{lib['name']} {lib['version']} - {lib['author']}")
            for t in list_templates():
                print(f"  {t['id']:<20} {t['version']:<8} {t['description']}")
        elif args.cmd == "show":
            t = load_template(args.template_id)
            print(f"{t['id']} {t['version']}: {t['description']}")
            for p in t["params"]:
                flag = "*" if p.get("required") else " "
                print(f" {flag} {p['name']:<18} {p.get('type', 'string'):<8} {p['description']}")
        elif args.cmd == "render":
            text = render_file(args.template_id, args.params)
            if args.output:
                Path(args.output).write_text(text, encoding="utf-8")
                print(f"Сохранено в {args.output}")
            else:
                print(text, end="")
        elif args.cmd == "render-all":
            out = Path(args.out_dir)
            out.mkdir(parents=True, exist_ok=True)
            for t in list_templates():
                (out / f"prompt_{t['id']}.txt").write_text(
                    render_file(t["id"], args.params), encoding="utf-8")
                print(f"prompt_{t['id']}.txt")
        elif args.cmd == "test":
            rows = run_tests(args.dir)
            text = report(rows)
            print(text, end="")
            if args.report:
                Path(args.report).write_text("# Результаты тестирования шаблонов\n\n" + text,
                                             encoding="utf-8")
            return 0 if all(r[-1] == "PASS" for r in rows) else 1
    except (TemplateError, yaml.YAMLError, OSError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

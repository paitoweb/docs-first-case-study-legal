#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown


DOCUMENT_WIDTH = 794


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Converte todos os arquivos Markdown de um diretório em PNGs "
            "com estilo jurídico, espelhando a estrutura de pastas."
        )
    )
    parser.add_argument(
        "--source",
        default="docs",
        help="Diretório de origem com arquivos Markdown. Padrão: docs",
    )
    parser.add_argument(
        "--output",
        default="docs-imgs",
        help="Diretório de saída para os PNGs. Padrão: docs-imgs",
    )
    parser.add_argument(
        "--keep-output",
        action="store_true",
        help="Não apaga o diretório de saída antes de regenerar os PNGs.",
    )
    return parser.parse_args()


def ensure_markdown_dependency() -> None:
    if not hasattr(markdown, "markdown"):
        raise RuntimeError(
            "O módulo Python 'markdown' não está disponível no ambiente atual."
        )


def discover_markdown_files(source_root: Path) -> list[Path]:
    return sorted(
        path
        for path in source_root.rglob("*.md")
        if path.is_file() and not any(part.startswith(".") for part in path.parts)
    )


def render_markdown_html(markdown_text: str, *, header_title: str, subtitle: str) -> str:
    html_body = markdown.markdown(
        markdown_text.replace(r"R\$", "R$"),
        extensions=["extra", "sane_lists"],
    )
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{header_title}</title>
  <style>
    :root {{
      --paper: #fffdf9;
      --ink: #161616;
      --muted: #66604f;
      --line: #c9bda7;
      --line-strong: #9f8c68;
    }}
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; padding: 0; background: #fff; }}
    body {{
      color: var(--ink);
      font-family: "Baskerville", "Times New Roman", Georgia, serif;
      line-height: 1.6;
    }}
    .sheet {{
      width: {DOCUMENT_WIDTH}px;
      margin: 0;
      background: var(--paper);
      border: 1px solid #d8d3c7;
      position: relative;
    }}
    .sheet::before {{
      content: "";
      position: absolute;
      inset: 22px;
      border: 1px solid rgba(159, 140, 104, 0.18);
      pointer-events: none;
    }}
    header {{
      padding: 54px 72px 28px;
      text-align: center;
    }}
    .kicker {{
      margin: 0 0 10px;
      font-family: "Helvetica Neue", Arial, sans-serif;
      font-size: 11px;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--muted);
    }}
    .header-rule {{
      width: 96px;
      height: 1px;
      background: var(--line-strong);
      margin: 12px auto 18px;
    }}
    header h1 {{
      margin: 0;
      font-size: 32px;
      line-height: 1.25;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.03em;
    }}
    .subtitle {{
      margin: 12px auto 0;
      max-width: 540px;
      font-size: 14px;
      color: var(--muted);
    }}
    article {{
      counter-reset: section;
      padding: 0 72px 60px;
      font-size: 15px;
    }}
    h1 {{
      margin: 0 0 28px;
      font-size: 29px;
      line-height: 1.3;
    }}
    h2 {{
      counter-increment: section;
      margin: 34px 0 14px;
      padding-top: 8px;
      border-top: 1px solid var(--line);
      font-size: 15px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
    }}
    h2::before {{
      content: counter(section, decimal-leading-zero) ". ";
      color: var(--line-strong);
    }}
    h3 {{
      margin: 24px 0 10px;
      font-size: 16px;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}
    p {{
      margin: 0 0 14px;
      text-align: justify;
    }}
    ul, ol {{
      margin: 0 0 14px;
      padding-left: 24px;
    }}
    li {{
      margin: 0 0 8px;
    }}
    code {{
      font-family: "Courier New", monospace;
      font-size: 0.92em;
      background: #f4efe6;
      border: 1px solid #e5dccb;
      padding: 1px 5px;
      border-radius: 3px;
    }}
    pre {{
      overflow: auto;
      margin: 18px 0;
      padding: 14px 16px;
      border: 1px solid #e5dccb;
      background: #fbf8f2;
    }}
    pre code {{
      border: 0;
      background: transparent;
      padding: 0;
    }}
    blockquote {{
      margin: 16px 0;
      padding: 10px 16px;
      border-left: 3px solid var(--line-strong);
      background: #faf6ef;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 18px 0 24px;
      font-size: 13px;
    }}
    thead th {{
      padding: 10px 8px;
      border: 1px solid var(--line-strong);
      background: #f3ecdf;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      font-size: 11.5px;
    }}
    tbody td {{
      padding: 10px 8px;
      border: 1px solid var(--line);
      vertical-align: top;
    }}
    .folio {{
      padding: 0 72px 36px;
      text-align: right;
      color: var(--muted);
      font-size: 12px;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }}
  </style>
</head>
<body>
  <main class="sheet">
    <header>
      <p class="kicker">Documento Jurídico</p>
      <div class="header-rule"></div>
      <h1>{header_title}</h1>
      <p class="subtitle">{subtitle}</p>
    </header>
    <article>{html_body}</article>
    <div class="folio">Peça demonstrativa</div>
  </main>
</body>
</html>
"""


def prepare_output_root(output_root: Path, *, keep_output: bool) -> None:
    if output_root.exists() and not keep_output:
        shutil.rmtree(output_root)
    output_root.mkdir(parents=True, exist_ok=True)


def mirror_directories(source_root: Path, output_root: Path) -> None:
    for directory in sorted(path for path in source_root.rglob("*") if path.is_dir()):
        relative = directory.relative_to(source_root)
        (output_root / relative).mkdir(parents=True, exist_ok=True)


def build_manifest(
    source_root: Path,
    output_root: Path,
    markdown_files: list[Path],
    temp_root: Path,
) -> list[dict[str, object]]:
    jobs: list[dict[str, object]] = []
    for md_path in markdown_files:
        relative = md_path.relative_to(source_root)
        html_path = temp_root / relative.with_suffix(".html")
        png_path = output_root / relative.with_suffix(".png")
        html_path.parent.mkdir(parents=True, exist_ok=True)
        png_path.parent.mkdir(parents=True, exist_ok=True)

        header_title = md_path.stem.replace("-", " ").replace("_", " ").upper()
        subtitle = f"Renderização jurídica de {relative.as_posix()}"
        html = render_markdown_html(
            md_path.read_text(encoding="utf-8"),
            header_title=header_title,
            subtitle=subtitle,
        )
        html_path.write_text(html, encoding="utf-8")

        jobs.append(
            {
                "html": str(html_path),
                "output": str(png_path),
                "width": DOCUMENT_WIDTH,
            }
        )
    return jobs


def run_swift_renderer(manifest_path: Path, helper_path: Path) -> None:
    command = [
        "swift",
        "-module-cache-path",
        "/tmp/swift-module-cache",
        str(helper_path),
        str(manifest_path),
    ]
    completed = subprocess.run(command, check=False)
    if completed.returncode != 0:
        raise RuntimeError(
            "Falha ao renderizar os HTMLs em PNG via WKWebView. "
            "Veja a saída acima para detalhes."
        )


def main() -> int:
    ensure_markdown_dependency()
    args = parse_args()

    project_root = Path.cwd()
    source_root = (project_root / args.source).resolve()
    output_root = (project_root / args.output).resolve()
    helper_path = (project_root / "scripts" / "render_html_manifest.swift").resolve()

    if not source_root.exists() or not source_root.is_dir():
        print(f"Diretório de origem não encontrado: {source_root}", file=sys.stderr)
        return 1

    if not helper_path.exists():
        print(f"Helper Swift não encontrado: {helper_path}", file=sys.stderr)
        return 1

    markdown_files = discover_markdown_files(source_root)
    if not markdown_files:
        print(f"Nenhum arquivo .md encontrado em {source_root}", file=sys.stderr)
        return 1

    prepare_output_root(output_root, keep_output=args.keep_output)
    mirror_directories(source_root, output_root)

    with tempfile.TemporaryDirectory(prefix="docs-imgs-") as temp_dir:
        temp_root = Path(temp_dir)
        jobs = build_manifest(source_root, output_root, markdown_files, temp_root)
        manifest_path = temp_root / "manifest.json"
        manifest_path.write_text(
            json.dumps(jobs, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        run_swift_renderer(manifest_path, helper_path)

    print(
        f"Renderização concluída: {len(markdown_files)} arquivo(s) em {output_root}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

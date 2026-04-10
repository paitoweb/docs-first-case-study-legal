#!/usr/bin/env python3

from __future__ import annotations

import argparse
import html
import re
import shutil
import sys
from pathlib import Path

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    LongTable,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    TableStyle,
)


LEFT_RIGHT_MARGIN = 2 * cm
TOP_BOTTOM_MARGIN = 3 * cm


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Converte todos os arquivos Markdown de um diretório em PDFs "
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
        default="docs-pdfs",
        help="Diretório de saída para os PDFs. Padrão: docs-pdfs",
    )
    parser.add_argument(
        "--keep-output",
        action="store_true",
        help="Não apaga o diretório de saída antes de regenerar os PDFs.",
    )
    return parser.parse_args()


def ensure_dependencies() -> None:
    missing: list[str] = []
    if not hasattr(markdown, "markdown"):
        missing.append("markdown")
    try:
        import bs4  # noqa: F401
    except ImportError:
        missing.append("beautifulsoup4")
    try:
        import reportlab  # noqa: F401
    except ImportError:
        missing.append("reportlab")

    if missing:
        joined = ", ".join(missing)
        raise RuntimeError(
            "Dependências ausentes: "
            f"{joined}. Instale com `python3 -m pip install --user {joined}`."
        )


def discover_markdown_files(source_root: Path) -> list[Path]:
    return sorted(
        path
        for path in source_root.rglob("*.md")
        if path.is_file() and not any(part.startswith(".") for part in path.parts)
    )


def prepare_output_root(output_root: Path, *, keep_output: bool) -> None:
    if output_root.exists() and not keep_output:
        shutil.rmtree(output_root)
    output_root.mkdir(parents=True, exist_ok=True)


def mirror_directories(source_root: Path, output_root: Path) -> None:
    for directory in sorted(path for path in source_root.rglob("*") if path.is_dir()):
        relative = directory.relative_to(source_root)
        (output_root / relative).mkdir(parents=True, exist_ok=True)


def normalize_text(text: str) -> str:
    cleaned = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    replacements = {
        r"R\$": "R$",
        "\u2011": "-",
        "\u2013": "-",
        "\u2014": "-",
    }
    for old, new in replacements.items():
        cleaned = cleaned.replace(old, new)
    return cleaned


def markdown_to_soup(markdown_text: str) -> BeautifulSoup:
    html_body = markdown.markdown(
        normalize_text(markdown_text),
        extensions=["extra", "sane_lists"],
    )
    return BeautifulSoup(f"<body>{html_body}</body>", "html.parser")


def build_styles():
    stylesheet = getSampleStyleSheet()

    base = ParagraphStyle(
        "LegalBody",
        parent=stylesheet["BodyText"],
        fontName="Times-Roman",
        fontSize=12,
        leading=18,
        alignment=TA_JUSTIFY,
        spaceAfter=9,
    )
    styles = {
        "body": base,
        "kicker": ParagraphStyle(
            "Kicker",
            parent=base,
            fontName="Helvetica",
            fontSize=9,
            leading=11,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#555555"),
            tracking=2,
            spaceAfter=8,
        ),
        "header_title": ParagraphStyle(
            "HeaderTitle",
            parent=base,
            fontName="Times-Bold",
            fontSize=14,
            leading=19,
            alignment=TA_CENTER,
            spaceAfter=8,
        ),
        "header_subtitle": ParagraphStyle(
            "HeaderSubtitle",
            parent=base,
            fontName="Times-Italic",
            fontSize=10,
            leading=14,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#555555"),
            spaceAfter=18,
        ),
        "h1": ParagraphStyle(
            "H1",
            parent=base,
            fontName="Times-Bold",
            fontSize=14,
            leading=19,
            alignment=TA_CENTER,
            spaceBefore=4,
            spaceAfter=14,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base,
            fontName="Times-Bold",
            fontSize=12.5,
            leading=17,
            spaceBefore=18,
            spaceAfter=8,
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=base,
            fontName="Times-Bold",
            fontSize=12,
            leading=16,
            spaceBefore=14,
            spaceAfter=6,
        ),
        "blockquote": ParagraphStyle(
            "Blockquote",
            parent=base,
            fontName="Times-Italic",
            leftIndent=18,
            borderPadding=0,
            spaceBefore=6,
            spaceAfter=10,
            textColor=colors.HexColor("#333333"),
        ),
        "code": ParagraphStyle(
            "Code",
            parent=base,
            fontName="Courier",
            fontSize=10,
            leading=13,
            leftIndent=10,
            rightIndent=10,
            backColor=colors.HexColor("#faf8f4"),
            borderColor=colors.HexColor("#aaaaaa"),
            borderWidth=0.5,
            borderPadding=8,
            spaceBefore=8,
            spaceAfter=10,
        ),
        "list": ParagraphStyle(
            "List",
            parent=base,
            leftIndent=18,
            firstLineIndent=0,
            spaceAfter=6,
        ),
        "table": ParagraphStyle(
            "Table",
            parent=base,
            fontSize=10.5,
            leading=13,
            spaceAfter=0,
        ),
    }
    return styles


def inline_to_markup(node) -> str:
    if isinstance(node, NavigableString):
        return html.escape(str(node))
    if not isinstance(node, Tag):
        return ""

    inner = "".join(inline_to_markup(child) for child in node.children)
    name = node.name.lower()

    if name in {"strong", "b"}:
        return f"<b>{inner}</b>"
    if name in {"em", "i"}:
        return f"<i>{inner}</i>"
    if name == "code":
        return f'<font name="Courier">{inner}</font>'
    if name == "br":
        return "<br/>"
    if name == "a":
        href = node.get("href")
        if href:
            return f'<u>{inner}</u> ({html.escape(href)})'
        return inner
    return inner


def paragraph_from_tag(tag: Tag, style: ParagraphStyle) -> Paragraph:
    markup = "".join(inline_to_markup(child) for child in tag.children).strip()
    if not markup:
        markup = "&nbsp;"
    return Paragraph(markup, style)


def list_item_flowables(
    tag: Tag,
    styles: dict[str, ParagraphStyle],
    *,
    ordered: bool,
    depth: int,
) -> list:
    flowables: list = []
    counter = 1
    for li in tag.find_all("li", recursive=False):
        inline_bits: list[str] = []
        nested_lists: list[Tag] = []
        for child in li.children:
            if isinstance(child, Tag) and child.name in {"ul", "ol"}:
                nested_lists.append(child)
            else:
                inline_bits.append(inline_to_markup(child))

        text = "".join(inline_bits).strip()
        bullet = f"{counter}." if ordered else "-"
        counter += 1
        item_style = ParagraphStyle(
            f"ListLevel{depth}",
            parent=styles["list"],
            leftIndent=18 + (depth * 14),
        )
        flowables.append(Paragraph(f"{bullet} {text or '&nbsp;'}", item_style))

        for nested in nested_lists:
            flowables.extend(
                list_item_flowables(
                    nested,
                    styles,
                    ordered=nested.name == "ol",
                    depth=depth + 1,
                )
            )
    return flowables


def table_from_tag(tag: Tag, styles: dict[str, ParagraphStyle]):
    rows = tag.find_all("tr")
    data = []
    for row in rows:
        cells = row.find_all(["th", "td"], recursive=False)
        parsed_row = []
        for cell in cells:
            parsed_row.append(paragraph_from_tag(cell, styles["table"]))
        data.append(parsed_row)

    if not data:
        return []

    table = LongTable(data, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f3ecdf")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 10.5),
                ("LEADING", (0, 0), (-1, -1), 13),
                ("GRID", (0, 0), (-1, -1), 0.6, colors.black),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    return [table, Spacer(1, 8)]


def node_to_flowables(node: Tag, styles: dict[str, ParagraphStyle]) -> list:
    name = node.name.lower()
    if name == "h1":
        return [paragraph_from_tag(node, styles["h1"])]
    if name == "h2":
        return [HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#999999")), Spacer(1, 4), paragraph_from_tag(node, styles["h2"])]
    if name == "h3":
        return [paragraph_from_tag(node, styles["h3"])]
    if name == "p":
        return [paragraph_from_tag(node, styles["body"])]
    if name == "blockquote":
        return [paragraph_from_tag(node, styles["blockquote"])]
    if name == "pre":
        return [Preformatted(node.get_text(), styles["code"])]
    if name == "hr":
        return [HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#444444")), Spacer(1, 8)]
    if name == "ul":
        return list_item_flowables(node, styles, ordered=False, depth=0)
    if name == "ol":
        return list_item_flowables(node, styles, ordered=True, depth=0)
    if name == "table":
        return table_from_tag(node, styles)
    return []


def build_story(markdown_text: str, *, header_title: str, subtitle: str):
    soup = markdown_to_soup(markdown_text)
    styles = build_styles()

    story = [
        Paragraph("DOCUMENTO JURIDICO", styles["kicker"]),
        HRFlowable(width="22%", thickness=0.8, color=colors.HexColor("#8d7a5b")),
        Spacer(1, 10),
        Paragraph(header_title, styles["header_title"]),
        Paragraph(subtitle, styles["header_subtitle"]),
    ]

    content_flowables: list = []
    for element in soup.body.children:
        if isinstance(element, NavigableString):
            if str(element).strip():
                content_flowables.append(
                    Paragraph(html.escape(str(element).strip()), styles["body"])
                )
            continue
        if isinstance(element, Tag):
            content_flowables.extend(node_to_flowables(element, styles))

    story.extend(content_flowables)
    return story


def draw_page_number(canvas, _doc) -> None:
    canvas.saveState()
    canvas.setFont("Times-Roman", 9)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawCentredString(A4[0] / 2.0, 1.6 * cm, str(canvas.getPageNumber()))
    canvas.restoreState()


def render_pdf(md_path: Path, pdf_path: Path, relative_path: Path) -> None:
    header_title = md_path.stem.replace("-", " ").replace("_", " ").upper()
    subtitle = f"Renderização jurídica de {relative_path.as_posix()}"
    story = build_story(md_path.read_text(encoding="utf-8"), header_title=header_title, subtitle=subtitle)

    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=LEFT_RIGHT_MARGIN,
        rightMargin=LEFT_RIGHT_MARGIN,
        topMargin=TOP_BOTTOM_MARGIN,
        bottomMargin=TOP_BOTTOM_MARGIN,
        title=header_title,
        author="Codex",
    )
    doc.build(story, onFirstPage=draw_page_number, onLaterPages=draw_page_number)


def main() -> int:
    ensure_dependencies()
    args = parse_args()

    project_root = Path.cwd()
    source_root = (project_root / args.source).resolve()
    output_root = (project_root / args.output).resolve()

    if not source_root.exists() or not source_root.is_dir():
        print(f"Diretório de origem não encontrado: {source_root}", file=sys.stderr)
        return 1

    markdown_files = discover_markdown_files(source_root)
    if not markdown_files:
        print(f"Nenhum arquivo .md encontrado em {source_root}", file=sys.stderr)
        return 1

    prepare_output_root(output_root, keep_output=args.keep_output)
    mirror_directories(source_root, output_root)

    for md_path in markdown_files:
        relative = md_path.relative_to(source_root)
        pdf_path = output_root / relative.with_suffix(".pdf")
        print(f"Renderizando {pdf_path}...")
        render_pdf(md_path, pdf_path, relative)
        print(f"PDF salvo em {pdf_path}")

    print(
        f"Renderização concluída: {len(markdown_files)} arquivo(s) em {output_root}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

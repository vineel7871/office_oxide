# SPDX-License-Identifier: MIT OR Apache-2.0
"""docbin_reader: an unofficial fork of OfficeOxide 0.1.17 with one fix for legacy .doc pictures.

The interface is the one of OfficeOxide 0.1.17; only the package name differs.

Quick start::

    from docbin_reader import Document

    with Document.open("report.docx") as doc:
        print(doc.plain_text())
        print(doc.to_markdown())

Editing::

    from docbin_reader import EditableDocument

    with EditableDocument.open("report.docx") as ed:
        ed.replace_text("{{NAME}}", "Alice")
        ed.save("out.docx")
"""

from docbin_reader._native import (
    Document,
    EditableDocument,
    IncompleteDocumentError,
    OfficeOxideError,
    ParseOptions,
    PptxWriter,
    XlsxWriter,
    create_from_markdown,
    extract_text,
    to_html,
    to_markdown,
    version,
)

__version__ = version()

__all__ = [
    "Document",
    "EditableDocument",
    "IncompleteDocumentError",
    "OfficeOxideError",
    "ParseOptions",
    "PptxWriter",
    "XlsxWriter",
    "__version__",
    "create_from_markdown",
    "extract_text",
    "to_html",
    "to_markdown",
    "version",
]

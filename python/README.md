# docbin-reader

An **unofficial fork** of [OfficeOxide](https://github.com/yfedoseev/office_oxide) 0.1.17,
published so that one fix can be used before it is available upstream. It is not the
official OfficeOxide, and it is not endorsed by or affiliated with the OfficeOxide project.

If you do not need the fix below, use the official package, `office-oxide`.

## What is different from OfficeOxide 0.1.17

- **Pictures in legacy `.doc` files are no longer skipped after a false match.** The scan
  for pictures in a `.doc` file treated some ordinary bytes, such as a picture's display
  size, as the start of a picture record and then skipped ahead by a length read from
  those bytes. Pictures after that point were left out without a warning. The scan now
  moves on by one byte when a candidate turns out not to be a picture. The change is in
  `src/doc/images.rs`.
- The Python package is named `docbin_reader` instead of `office_oxide`. Nothing else in
  the interface changes.

## Install and use

```
pip install docbin-reader==0.1.17.1
```

```python
from docbin_reader import Document

with Document.open("report.doc") as doc:
    print(doc.to_markdown_with_images())
```

Wheels are published for Linux x86_64 and Windows x86_64 only, for Python 3.10 and later.

## Licence

The code is licensed under `MIT OR Apache-2.0`, as OfficeOxide is. See `LICENSE-MIT`,
`LICENSE-APACHE` and `NOTICE`. "OfficeOxide" and "office_oxide" are trademarks of their
owner and are used here only to say what this package is derived from; see
`TRADEMARKS.md`.

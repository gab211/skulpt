# CodeRoom Skulpt – December 2026

Release date: 2026-12-30

## Official Skulpt upstream integration

- Integrated official Skulpt upstream through commit `714db3de58c1594b8bc1921ec19e98fa64363476`.
- Updated the Python 3 runtime and object model, including upstream `typing` and `dataclasses` support and the updated JSON implementation.

## CodeRoom fixes and extensions

- Fixed BoolOp compiler temporaries across suspensions.
- Removed automatic forwarding of host authorization credentials.
- Added NumPy compatibility fixes and integrated `numpy.random`.
- Added an `enum` module, an `abc` module, and a `statistics` module.
- Preserved `collections` support and the CodeRoom Spreadsheet integration.

## Known limitations

- CPython compatibility is not complete.
- NumPy, `enum`, and `abc` implementations provide limited compatibility.
- `statistics` focuses on `int` and `float`; `Decimal` and `Fraction` are not supported.
- Assignment expressions (the walrus operator) and structural pattern matching are not supported.
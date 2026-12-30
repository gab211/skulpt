# CodeRoom Python 3 CE

### An extended Skulpt distribution for modern Python education

CodeRoom Python 3 CE (Client Execution) is an independently maintained, education-oriented distribution of [Skulpt](https://github.com/skulpt/skulpt), the JavaScript implementation of Python. It builds on the substantial work of the Skulpt authors and contributors to bring selected Python 3 features to browser-based learning.

It adds educational NumPy and random-number functionality, spreadsheet integration, and compact `abc`, `enum`, and `statistics` implementations, alongside compiler and networking fixes. Compatibility is selective, not equivalent to CPython.

## Try it online

[![Open CodeRoom Studio](https://img.shields.io/badge/CodeRoom%20Studio-Open%20demo-blue)](https://coderoom.studio)

[Open CodeRoom Studio](https://coderoom.studio)

This distribution is already available in CodeRoom Studio as "Python - Browser". Write and execute Python directly in your browser without installing a local Python environment.

CodeRoom Studio extends the runtime with an integrated development and learning environment for programming, interactive simulations, data analysis, AI-assisted software development and experimental AI research.

### Explore the CodeRoom Studio ecosystem

- **Integrated Development Environment** – Code editing, debugging and multi-file Python projects directly in the browser.
- **pygame** – Interactive graphics, animations and game development.
- **frameCraft** – A framework for games, interactive simulations and agent-based experiments.
- **DataLabs** – Interactive experiments, parameter exploration, data visualization and statistical analysis.
- **WebMCP** – Integration with AI agents for AI-assisted programming, project creation, modification and experimentation.
- **AI Simulations** – Reproducible simulation environments for exploring autonomous agents, decision-making strategies and intelligent systems.
- **AI Labs** *(in development)* – Interactive learning and experimentation environments for artificial intelligence, agent behavior and comparative model testing.
- **Quantitative AI Evaluation** *(in development)* – Systematic measurement and comparison of AI model performance using reproducible tasks, controlled experimental conditions, measurable objectives and statistical analysis.

These capabilities are designed to support computer science education, university teaching and experimental research, enabling learners and researchers to develop, observe, measure and compare AI-driven solutions within a common browser-based environment.

This repository provides the underlying Python runtime. The additional tools, frameworks and experimental environments are part of the [CodeRoom Studio](https://coderoom.studio) ecosystem.


## Contents

- [Why CodeRoom Python 3 CE?](#why-coderoom-python-3-ce)
- [Modern Python features](#modern-python-features)
- [Extended standard library](#extended-standard-library)
- [Comparison with official Skulpt](#comparison-with-official-skulpt)
- [Python examples](#python-examples)
- [Compatibility and limitations](#compatibility-and-limitations)
- [Building and embedding](#building-and-embedding)
- [Release history](#release-history)
- [Credits and license](#credits-and-license)

## Why CodeRoom Python 3 CE?

The distribution supports schools, computer science education, universities and introductory programming courses. It provides a browser-oriented environment for object-oriented programming, mathematics and statistics, scientific and numerical experiments, interactive simulations, educational game development and AI-assisted programming education. Some activities require a host platform such as CodeRoom Studio.

## Modern Python features

The runtime supports selected features, subject to the compatibility limitations below. Individual edge cases can differ from CPython.

| Area | Selected features |
| --- | --- |
| Objects | Classes and constructors; single and multiple inheritance; polymorphism; `super()` |
| Class design | Static methods, class methods, properties with getters and setters, operator overloading |
| Structured models | Abstract base classes, enumerations, dataclasses, type annotations |
| Expressions | f-strings and formatting, comprehensions, extended unpacking and dictionary merging with `**` |
| Functions | Generators and `yield from`, closures and `nonlocal` |
| Errors | Custom exceptions |

## Extended standard library

The table describes selected functionality, not complete CPython or NumPy APIs. NumPy is a third-party library, not part of Python's standard library.

| Module | Selected functionality | Origin and scope |
| --- | --- | --- |
| `abc` | `ABC`, `ABCMeta`, `abstractmethod`; abstract-method instantiation checks | CodeRoom; partial |
| `enum` | `Enum`, `IntEnum`, `auto`, `unique`, member lookup and iteration | CodeRoom; partial |
| `statistics` | Mean, medians, mode, multimode, sample and population variance and standard deviation | CodeRoom; partial; intended for `int` and `float`, not `Decimal` or `Fraction` |
| `dataclasses` | Dataclass decorator and selected field functionality | Integrated upstream; partial |
| `typing` | Selected annotation and typing helpers | Integrated upstream; partial |
| `collections` | `Counter` and other selected collection types | Integrated upstream; partial |
| `json` | JSON encoding and decoding | Integrated upstream; selected functionality |
| `numpy` | Arrays, `arange` and selected numerical operations | CodeRoom integration; educational subset |
| `numpy.random` | `RandomState`, seeding and selected random generation functions | CodeRoom integration; partial; see its [notes](src/lib/numpy/random/README.md) |
| `spreadsheet` | Integration with a host-provided spreadsheet | CodeRoom integration; host-dependent, not a standalone CPython spreadsheet library |

## Comparison with official Skulpt

This comparison is against the integrated official Skulpt commit [714db3de58c1594b8bc1921ec19e98fa64363476](https://github.com/skulpt/skulpt/commit/714db3de58c1594b8bc1921ec19e98fa64363476), dated December 10, 2026, not against later upstream changes. It describes repository contents, not a general ranking.

| Area | Official Skulpt at integrated commit | CodeRoom Python 3 CE |
| --- | --- | --- |
| `abc` | Placeholder that reports the module is unsupported | Partial implementation with abstract-method checks |
| `enum`, `statistics` | No module at the corresponding paths | Compact partial implementations |
| NumPy, NumPy random | No modules at the corresponding paths | Educational NumPy subset and partial `numpy.random` integration |
| Spreadsheet | No module at the corresponding path | Host-dependent spreadsheet integration |
| Boolean expressions and suspensions | Compiler without the CodeRoom temporary-handling change | Fix for BoolOp temporaries across suspensions, with regression test |
| HTTP credentials | Upstream request behavior | Removes automatic forwarding of host authorization credentials |
| `typing`, `dataclasses`, `json`, `collections` | Present in the integrated upstream | Retained from upstream |

## Python examples

Each example is independent and can be run in the distribution's Python 3 environment.

### Modern object-oriented programming

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum

class Subject(Enum):
    MATH = "Mathematics"

class Activity(ABC):
    @abstractmethod
    def describe(self):
        pass

@dataclass
class Lesson(Activity):
    title: str
    subject: Subject

    def describe(self):
        return self.subject.value + ": " + self.title

lesson = Lesson("Exploring shapes", Subject.MATH)
print(lesson.describe())
```

### Statistics and data analysis

```python
from collections import Counter
from statistics import mean, median

scores = [3, 4, 4, 5, 4]
print("Mean:", mean(scores))
print("Median:", median(scores))
print("Counts:", Counter(scores).most_common())
```

### Numerical computing

```python
import numpy as np

values = np.array([1, 2, 3])
steps = np.arange(3)
print("Values:", values)
print("Steps:", steps)
print("Twice the values:", values * 2)
print("Combined:", values + steps)
```

## Compatibility and limitations

- This is not a complete CPython implementation; only selected Python 3 language features and standard library functionality are available.
- Structural pattern matching (`match`/`case`) and assignment expressions (`:=`) are not supported.
- General `pip` package installation is not supported. Libraries must be implemented or supplied by the embedding environment.
- NumPy is an educational subset; APIs and behavior are not fully compatible with NumPy for CPython.
- The browser-specific execution environment and host-provided integrations differ from a local Python installation. Availability of platform features depends on the host.

## Building and embedding

### Installation and dependencies

Clone this repository and install Node.js and npm. From the repository directory, install the dependencies listed in `package.json`:

```sh
npm install
```

### Build and test

```sh
npm run build
npm test
```

`npm run dist` runs the build, tests and documentation generation and copies distribution files to the documentation tree. The build produces `dist/skulpt.min.js` and `dist/skulpt-stdlib.js`. For development, `npm run devbuild` produces a development build; see [HACKING.md](HACKING.md) for further development and contribution guidance.

### JavaScript embedding

Load `dist/skulpt.min.js` followed by `dist/skulpt-stdlib.js` in your page. Configure Python 3 mode and supply output and module-reading callbacks:

```html
<script src="dist/skulpt.min.js"></script>
<script src="dist/skulpt-stdlib.js"></script>
<script>
Sk.configure({
    __future__: Sk.python3,
    output: text => console.log(text),
    read: name => {
        if (!Sk.builtinFiles || Sk.builtinFiles.files[name] === undefined) {
            throw new Error("Module file not found: " + name);
        }
        return Sk.builtinFiles.files[name];
    }
});
Sk.misceval.asyncToPromise(() =>
    Sk.importMainWithBody("<stdin>", false, "print('Hello from Python')", true)
).catch(error => console.error(error.toString()));
</script>
```

Paths are relative to the hosting page. More examples are in [example/](example/). The [previous README](UPSTREAM_README.md) is preserved as historical upstream-oriented documentation; some of its statements are outdated.

## Release history

The intended distribution designation is **CodeRoom Skulpt 2026.12**, independent of the official Skulpt version number. See the [CodeRoom changelog](CODEROOM_CHANGELOG.md) for the integration, extensions and known limitations.

## Credits and license

CodeRoom Python 3 CE depends on the [original Skulpt project](https://github.com/skulpt/skulpt) and the extensive work of its authors and [contributors](https://github.com/skulpt/skulpt/graphs/contributors). Skulpt was started by Scott Graham and maintained by Brad Miller with core contributors including Albert-Jan Nijburg, Scott Rixner and Meredydd Luff. We gratefully acknowledge their work and the many contributors recorded in the project history. CodeRoom-specific additions are identified above and in the changelog.

The existing [LICENSE](LICENSE) and all applicable copyright and license notices remain unchanged; consult those files for the complete terms.

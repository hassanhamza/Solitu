# Solitu

[![Build Status](https://github.com/hassanhamza/Solitu/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/hassanhamza/Solitu/actions/workflows/ci.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-brightgreen.svg)](http://opensource.org/licenses/MIT)

**Context aware, pluggable and customizable PII de-identification service for text and images.**

## Overview

`solitu` is a convenience meta-package that references and installs
[solitu-analyzer](https://github.com/hassanhamza/Solitu/tree/main/solitu-analyzer) and
[solitu-anonymizer](https://github.com/hassanhamza/Solitu/tree/main/solitu-anonymizer), the PII detection and
anonymization engines from the [Solitu](https://github.com/hassanhamza/Solitu) project.

> **Note:** This package contains no code of its own. It simply pulls in `solitu-analyzer` and
> `solitu-anonymizer` as dependencies. For the full feature set, documentation, and source code
> please refer to the
> [solitu-analyzer README](https://github.com/hassanhamza/Solitu/blob/main/solitu-analyzer/README.md)
> and the
> [solitu-anonymizer README](https://github.com/hassanhamza/Solitu/blob/main/solitu-anonymizer/README.md).

## Installation

```bash
pip install solitu
```

This will install `solitu-analyzer`, `solitu-anonymizer`, and their dependencies.

## Usage

```python
from solitu_analyzer import AnalyzerEngine
from solitu_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

results = analyzer.analyze(text="My name is John Doe", language="en")
anonymized = anonymizer.anonymize(text="My name is John Doe", analyzer_results=results)
print(anonymized)
```

## Documentation

For full documentation, visit [https://hassanhamza.github.io/Solitu](https://hassanhamza.github.io/Solitu).

## Acknowledgements

The idea of publishing a top-level `solitu` package that bundles `solitu-analyzer` and
`solitu-anonymizer` was originally proposed and implemented by
**Sakthi Santhosh Anumand** and **Harsha Vardhan**. We thank them for the initiative and for
making Solitu more accessible to the community.

## License

MIT License. See [LICENSE](https://github.com/hassanhamza/Solitu/blob/main/LICENSE) for details.


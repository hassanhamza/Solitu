"""A Python CLI for analyzing PII Entities with the Solitu framework."""

import importlib.metadata

try:
    __version__ = importlib.metadata.version("solitu-cli")
except importlib.metadata.PackageNotFoundError:
    __version__ = "0.0.0"

APP_DESCRIPTION = __doc__
SHELL_NAME = "solitu"

APP_VERSION = __version__

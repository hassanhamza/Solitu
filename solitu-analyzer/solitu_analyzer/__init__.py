# isort: skip_file
"""Solitu analyzer package."""

import logging

from solitu_analyzer.analysis_explanation import AnalysisExplanation
from solitu_analyzer.recognizer_result import RecognizerResult
from solitu_analyzer.dict_analyzer_result import DictAnalyzerResult
from solitu_analyzer.entity_recognizer import EntityRecognizer
from solitu_analyzer.local_recognizer import LocalRecognizer
from solitu_analyzer.pattern import Pattern
from solitu_analyzer.pattern_recognizer import PatternRecognizer
from solitu_analyzer.remote_recognizer import RemoteRecognizer
from solitu_analyzer.lm_recognizer import LMRecognizer
from solitu_analyzer.recognizer_registry import RecognizerRegistry
from solitu_analyzer.analyzer_engine import AnalyzerEngine
from solitu_analyzer.batch_analyzer_engine import BatchAnalyzerEngine
from solitu_analyzer.analyzer_request import AnalyzerRequest
from solitu_analyzer.context_aware_enhancers import ContextAwareEnhancer
from solitu_analyzer.context_aware_enhancers import LemmaContextAwareEnhancer
from solitu_analyzer.context_aware_enhancers import PhraseContextAwareEnhancer
from solitu_analyzer.context_aware_enhancers import CompositeContextAwareEnhancer
from solitu_analyzer.text_normalizers import TextNormalizer
from solitu_analyzer.text_normalizers import NormalizedText
from solitu_analyzer.text_normalizers import NoOpTextNormalizer
from solitu_analyzer.text_normalizers import FullWidthAndInvisibleCharsNormalizer
from solitu_analyzer.analyzer_engine_provider import AnalyzerEngineProvider

# Define default loggers behavior

# 1. solitu_analyzer logger
logging.getLogger("solitu-analyzer").addHandler(logging.NullHandler())

# 2. decision_process logger.
# Setting the decision_process trace here as we would want it
# to be activated using a parameter to AnalyzeEngine and not by default.
decision_process_logger = logging.getLogger("decision_process")
ch = logging.StreamHandler()
formatter = logging.Formatter("[%(asctime)s][%(name)s][%(levelname)s]%(message)s")
ch.setFormatter(formatter)
decision_process_logger.addHandler(ch)
decision_process_logger.setLevel("INFO")
__all__ = [
    "Pattern",
    "AnalysisExplanation",
    "RecognizerResult",
    "DictAnalyzerResult",
    "EntityRecognizer",
    "LocalRecognizer",
    "PatternRecognizer",
    "RemoteRecognizer",
    "LMRecognizer",
    "RecognizerRegistry",
    "AnalyzerEngine",
    "AnalyzerRequest",
    "ContextAwareEnhancer",
    "LemmaContextAwareEnhancer",
    "PhraseContextAwareEnhancer",
    "CompositeContextAwareEnhancer",
    "TextNormalizer",
    "NormalizedText",
    "NoOpTextNormalizer",
    "FullWidthAndInvisibleCharsNormalizer",
    "BatchAnalyzerEngine",
    "AnalyzerEngineProvider",
]

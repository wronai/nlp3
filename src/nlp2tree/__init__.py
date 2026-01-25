"""NLP2Tree - Legacy compatibility alias for NLP3Tree

This module provides backward compatibility.
Use nlp3 for new development.
"""

import warnings
warnings.warn(
    "nlp2tree is deprecated. Use nlp3 instead.",
    DeprecationWarning,
    stacklevel=2
)

# Import everything from nlp3 for compatibility
from nlp3 import *

__version__ = "0.1.0"
__author__ = "WronAI"

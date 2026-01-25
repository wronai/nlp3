"""NLP2Tree CLI entry point - Legacy compatibility"""

import warnings
warnings.warn(
    "nlp2tree is deprecated. Use 'python -m nlp3' instead.",
    DeprecationWarning,
    stacklevel=2
)

from nlp3.cli import app

if __name__ == "__main__":
    app()

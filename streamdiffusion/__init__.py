import os
import sys
from pkgutil import extend_path


__path__ = extend_path(__path__, __name__)

_REPO_ROOT = os.path.dirname(os.path.dirname(__file__))
_SRC_ROOT = os.path.join(_REPO_ROOT, "src")
_SRC_PACKAGE = os.path.join(_SRC_ROOT, "streamdiffusion")
if os.path.isdir(_SRC_ROOT) and _SRC_ROOT not in sys.path:
    sys.path.insert(0, _SRC_ROOT)
if os.path.isdir(_SRC_PACKAGE) and _SRC_PACKAGE not in __path__:
    __path__.append(_SRC_PACKAGE)

from .pipeline import StreamDiffusion  # noqa: E402

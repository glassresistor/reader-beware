"""Pytest configuration so `import beware` works when running from the repo.

Inserts the repo root (the directory containing this file and the
``beware/`` package) into ``sys.path``.  Do NOT insert a parent directory:
that would put sibling directories on the path and let any stray copy of
the ``beware`` package shadow the one in the repo.
"""

import os
import sys

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, REPO_ROOT)

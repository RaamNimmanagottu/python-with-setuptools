"""Lets you run the package with: python -m textstats <file>"""

import sys

from .cli import main

sys.exit(main())

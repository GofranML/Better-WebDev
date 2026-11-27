"""Allow running `python -m better_webdev`."""

import sys
from .cli import main

if __name__ == "__main__":
    sys.exit(main())

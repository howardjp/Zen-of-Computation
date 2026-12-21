PYTHON ?= python3

.PHONY: check build editions posts outline clean

check:
	$(PYTHON) scripts/check.py

build:
	$(PYTHON) scripts/build.py

editions:
	$(PYTHON) scripts/build.py --html --epub --blog-tabs

posts:
	$(PYTHON) scripts/build.py --blog-tabs

outline:
	$(PYTHON) scripts/build.py --outline OUTLINE.md

clean:
	rm -rf build

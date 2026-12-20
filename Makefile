PYTHON ?= python3

.PHONY: check build editions outline clean

check:
	$(PYTHON) scripts/check.py

build:
	$(PYTHON) scripts/build.py

editions:
	$(PYTHON) scripts/build.py --html --epub

outline:
	$(PYTHON) scripts/build.py --outline OUTLINE.md

clean:
	rm -rf build

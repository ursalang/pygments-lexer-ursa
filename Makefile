# Makefile for pygments-lexer-ursa
#
# Copyright (C) Reuben Thomas 2023-2026
# See COPYING for license

test:
	tox

dist:
	git diff --exit-code && \
	rm -rf ./dist && \
	mkdir dist && \
	python -m build

.PHONY:	dist

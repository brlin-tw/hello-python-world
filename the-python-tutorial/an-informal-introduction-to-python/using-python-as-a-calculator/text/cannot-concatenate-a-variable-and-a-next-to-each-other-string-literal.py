#!/usr/bin/env python3
# Cannot concatenate a variable and a next-to-each-other string literal
# in Python.
#
# NOTE: This program does not work
#
# Copyright 2026 Python Software Foundation
# SPDX-License-Identifier: PSF-2.0 OR 0BSD

prefix = 'Py'
prefix 'thon'  # can't concatenate a variable and a string literal
#   File "<stdin>", line 1
#     prefix 'thon'
#            ^^^^^^
# SyntaxError: invalid syntax

('un' * 3) 'ium'
#   File "<stdin>", line 1
#     ('un' * 3) 'ium'
#                ^^^^^
# SyntaxError: invalid syntax

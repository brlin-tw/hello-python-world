#!/usr/bin/env python3
# Demonstrating on how to create a new string using an existing one as a base in Python.
#
# Copyright 2026 Python Software Foundation
# SPDX-License-Identifier: PSF-2.0 OR 0BSD

word = 'Python'

print('J' + word[1:])  # 'Jython'

print(word[:2] + 'py')  # 'Pypy'

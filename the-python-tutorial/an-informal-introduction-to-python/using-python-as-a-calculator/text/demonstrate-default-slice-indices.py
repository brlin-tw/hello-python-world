#!/usr/bin/env python3
# Demonstrating on how to use default slice indices in Python.
#
# Copyright 2026 Python Software Foundation
# SPDX-License-Identifier: PSF-2.0 OR 0BSD

word = 'Python'

print(word[:2])   # character from the beginning to position 2 (excluded)

print(word[4:])   # characters from position 4 (included) to the end

print(word[-2:])  # characters from the second-last (included) to the end

print(word[:2] + word[2:]) # 'Python'

print(word[:4] + word[4:]) # 'Python'

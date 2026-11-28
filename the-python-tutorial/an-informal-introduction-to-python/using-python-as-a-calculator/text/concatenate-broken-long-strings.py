#!/usr/bin/env python3
# Demonstrating on how to concatenate broken long strings in Python.
#
# Copyright 2026 Python Software Foundation
# SPDX-License-Identifier: PSF-2.0 OR 0BSD

text = ('Put several strings within parentheses ' # trailing word seperator here
        'to have them joined together.')
print(text)

# Parentheses can be used to break long expressions across multiple lines
print((3
    * 2
)) # 6

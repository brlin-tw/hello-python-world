#!/usr/bin/env python3
# Demonstrating the use of the print() function to output strings in Python.
#
# NOTE: The literal `s` line does not output anything except in interactive mode.
#
# Copyright 2026 Python Software Foundation
# SPDX-License-Identifier: PSF-2.0 OR 0BSD

s = 'First line.\nSecond line.'  # \n means newline
s  # without print(), special characters are included in the string

print(s)  # with print(), special characters are interpreted, so \n produces new line

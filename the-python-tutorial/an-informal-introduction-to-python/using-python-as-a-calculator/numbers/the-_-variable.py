#!/usr/bin/env python3
# Demonstrating the use of the _ variable in Python
#
# Note that this will NOT work("NameError: name '_' is not defined") as
# the _ variable is only available in interactive mode.
#
# Copyright 2026 Python Software Foundation
# Copyright 2026 林博仁(Buo-ren Lin) <buo.ren.lin@gmail.com>
# SPDX-License-Identifier: PSF-2.0 OR 0BSD

tax = 12.5 / 100
price = 100.50
price * tax

price + _

round(_, 2)

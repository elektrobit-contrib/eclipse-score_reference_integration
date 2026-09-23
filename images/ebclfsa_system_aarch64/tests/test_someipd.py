# *******************************************************************************
# Copyright (c) 2026 Contributors to the Eclipse Foundation
#
# See the NOTICE file(s) distributed with this work for additional
# information regarding copyright ownership.
#
# This program and the accompanying materials are made available under the
# terms of the Apache License Version 2.0 which is available at
# https://www.apache.org/licenses/LICENSE-2.0
#
# SPDX-License-Identifier: Apache-2.0
# *******************************************************************************


def test_someipd_help(target):
    # someipd links against the vsomeip shared libraries which are not on the
    # default library search path, so it must be pointed to via LD_LIBRARY_PATH.
    exit_code, output = target.execute("LD_LIBRARY_PATH=/system/lib /system/bin/someipd --help")

    assert exit_code == 0, f"someipd --help failed: {output}"
    assert b"Syntax: someipd" in output, f"someipd --help did not print help text: {output}"

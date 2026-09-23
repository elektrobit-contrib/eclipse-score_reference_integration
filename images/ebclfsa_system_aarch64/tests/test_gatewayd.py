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


def test_gatewayd_help(target):
    # score_com_serializer.so is loaded by gatewayd at runtime and is not on the
    # default library search path, so it must be pointed to via LD_LIBRARY_PATH.
    exit_code, output = target.execute(
        "LD_LIBRARY_PATH=/system/data/system/lib /system/bin/gatewayd --help"
    )

    assert exit_code == 0, f"gatewayd --help failed: {output}"
    assert b"Syntax: gatewayd" in output, f"gatewayd --help did not print help text: {output}"

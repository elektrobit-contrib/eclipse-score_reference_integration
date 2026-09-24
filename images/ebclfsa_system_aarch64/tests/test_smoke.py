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


def test_launch_manager_is_running(target):
    exit_code, output = target.execute("pidof launch_manager")

    assert exit_code == 0, f"launch_manager is not running: {output}"


def test_control_daemon_is_running(target):
    exit_code, output = target.execute("pidof control_daemon")

    assert exit_code == 0, f"control_daemon is not running: {output}"


def test_cpp_supervised_app_is_running(target):
    exit_code, output = target.execute("pidof cpp_supervised_app")

    assert exit_code == 0, f"cpp_supervised_app is not running: {output}"


def test_gatewayd_help(target):
    # score_com_serializer.so is loaded by gatewayd at runtime and is not on the
    # default library search path, so it must be pointed to via LD_LIBRARY_PATH.
    exit_code, output = target.execute("LD_LIBRARY_PATH=/system/data/system/lib /system/bin/gatewayd --help")

    assert exit_code == 0, f"gatewayd --help failed: {output}"
    assert b"Syntax: gatewayd" in output, f"gatewayd --help did not print help text: {output}"


def test_someipd_help(target):
    # someipd links against the vsomeip shared libraries which are not on the
    # default library search path, so it must be pointed to via LD_LIBRARY_PATH.
    exit_code, output = target.execute("LD_LIBRARY_PATH=/system/lib /system/bin/someipd --help")

    assert exit_code == 0, f"someipd --help failed: {output}"
    assert b"Syntax: someipd" in output, f"someipd --help did not print help text: {output}"


def test_someipd_is_running(target):
    exit_code, output = target.execute("pidof someipd")

    assert exit_code == 0, f"someipd is not running: {output}"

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
import time


def test_launch_manager_is_killed_when_fallback_run_target_is_entered(target):
    exit_code, output = target.execute("pidof launch_manager")
    assert exit_code == 0, f"launch_manager is not running: {output}"
    initial_pid = output.split()[0]

    exit_code, output = target.execute("killall -9 cpp_supervised_app")
    assert exit_code == 0, f"failed to kill cpp_supervised_app: {output}"

    # Give the system a moment to react to the killed process.
    for _ in range(30):
        exit_code, output = target.execute("pidof launch_manager")
        if exit_code != 0:
            break
        time.sleep(1)
    else:
        raise AssertionError(f"launch_manager (pid {initial_pid}) was not killed")

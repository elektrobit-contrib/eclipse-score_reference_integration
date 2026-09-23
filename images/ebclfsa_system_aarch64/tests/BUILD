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
load("@score_itf//:defs.bzl", "py_itf_test")

py_itf_test(
    name = "itf",
    srcs = [
        "test_gatewayd.py",
        "test_launch_manager.py",
        "test_someipd.py",
    ],
    args = [
        "--qemu-config=$(location //images/ebclfsa_system_aarch64:qemu_config)",
        "--qemu-kernel=$(location //images/ebclfsa_system_aarch64:kernel)",
        "--qemu-rootfs=$(location //images/ebclfsa_system_aarch64:rootfs)",
    ],
    data = [
        "//images/ebclfsa_system_aarch64:qemu_config",
        "//images/ebclfsa_system_aarch64:kernel",
        "//images/ebclfsa_system_aarch64:rootfs",
    ],
    plugins = [
        "@score_itf//score/itf/plugins:qemu_plugin",
    ],
)

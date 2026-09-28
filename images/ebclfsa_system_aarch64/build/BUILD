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
load("@rules_pkg//pkg:tar.bzl", "pkg_tar")

genrule(
    name = "extract-fastdev-image",
    srcs = ["@eb_corbos_toolkit_fastdev_archive//file"],
    outs = [
        "ebcl-qemuarm64/fastdev-trixie-ebclfsa-ebcl-qemuarm64.wic",
        "ebcl-qemuarm64/fastdev-trixie-ebclfsa-ebcl-qemuarm64-vmlinux",
    ],
    cmd = "tar xzf $(location @eb_corbos_toolkit_fastdev_archive//file) -C $(RULEDIR)/ebcl-qemuarm64 && chmod +w $(RULEDIR)/ebcl-qemuarm64/fastdev-trixie-ebclfsa-ebcl-qemuarm64.wic",
    visibility = ["//visibility:public"],
)

pkg_tar(
    name = "system_pkg_tar",
    srcs = [
        "//images/ebclfsa_system_aarch64/system:system_pkg_files",
        #"//images/ebclfsa_system_aarch64/system:vsomeip_libs_pkg_files",
    ],
    package_dir = "/system",
    mode = "0755",
    visibility = ["//visibility:public"],
)

pkg_tar(
    name = "crinit_config_tar",
    srcs = [
        "//images/ebclfsa_system_aarch64/build/config-overlay:etc/crinit/crinit.d/launch-manager.crinit",
    ],
    mode = "0644",
    package_dir = "/etc/crinit/crinit.d",
)

pkg_tar(
    name = "launch_manager_script_tar",
    srcs = [
        "//images/ebclfsa_system_aarch64/build/config-overlay:usr/bin/start-launch-manager.sh",
        "//images/ebclfsa_system_aarch64/build/config-overlay:usr/bin/stop-ut-server-heartbeat.sh",
    ],
    mode = "0755",
    package_dir = "/usr/bin",
)

pkg_tar(
    name = "launch_manager_config_tar",
    srcs = ["//images/ebclfsa_system_aarch64/system:system_configs_public"],
    package_dir = "/",
)

pkg_tar(
    name = "network_config_tar",
    srcs = [
        "//images/ebclfsa_system_aarch64/build/config-overlay:etc/config/network",
    ],
    mode = "0644",
    package_dir = "/etc/config",
    visibility = ["//visibility:public"],
)

genrule(
    name = "system-image",
    srcs = [
        ":extract-fastdev-image",
        ":crinit_config_tar",
        ":launch_manager_config_tar",
        ":launch_manager_script_tar",
        ":network_config_tar",
        ":system_pkg_tar",
        "//images/ebclfsa_aarch64/build:build_image.sh",
    ],
    outs = [
        "ebcl-qemuarm64-deployed/fastdev-trixie-ebclfsa-ebcl-qemuarm64.wic",
        "ebcl-qemuarm64-deployed/fastdev-trixie-ebclfsa-ebcl-qemuarm64-vmlinux",
    ],
    cmd = "$(location //images/ebclfsa_aarch64/build:build_image.sh) $(RULEDIR) $(RULEDIR)/ebcl-qemuarm64 $(RULEDIR)/ebcl-qemuarm64-deployed $(location :system_pkg_tar) $(location :crinit_config_tar) $(location :launch_manager_config_tar) $(location :launch_manager_script_tar) $(location :network_config_tar)",
    visibility = ["//visibility:public"],
)

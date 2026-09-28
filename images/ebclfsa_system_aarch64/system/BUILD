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
load("@rules_pkg//pkg:mappings.bzl", "pkg_attributes", "pkg_files")
load("@score_lifecycle//:defs.bzl", "launch_manager_config")
load("//bazel_common:bundlers.bzl", "score_pkg_bundle")

launch_manager_config(
    name = "system_configs",
    config = ":launch_manager_config.json",
    flatbuffer_out_dir = "etc",
)
# someipd dynamically links/loads the vsomeip shared libraries at runtime; ship
# them so they can be found via LD_LIBRARY_PATH.
# pkg_files(
#     name = "vsomeip_libs_pkg_files",
#     srcs = ["@@score_someip_gateway++_repo_rules3+vsomeip//:vsomeip"],
#     attributes = pkg_attributes(mode = "0755"),
#     prefix = "lib",
#     visibility = ["//visibility:public"],
# )
filegroup(
    name = "system_configs_public",
    srcs = [":system_configs"],
    visibility = ["//visibility:public"],
)

score_pkg_bundle(
    name = "system",
    bins = [
        "@score_lifecycle//score/launch_manager:launch_manager",
        "@score_lifecycle//examples/cpp_supervised_app",
        "@score_lifecycle//examples/control_application:control_daemon",
        # "@score_someip_gateway//score/gatewayd",
        # "@score_someip_gateway//score/someipd",
    ],
    custom_layout = {
        ":system_configs": "etc/",
        "//showcases/simple_lifecycle/configs:logging.json": "etc/logging.json",
        # gatewayd dynamically loads this serializer plugin at runtime; ship it so
        # it can be found via LD_LIBRARY_PATH.
        #"@score_someip_gateway//score/serializer:null_serializer": "lib/score_com_serializer.so",
        # vsomeip runtime configuration read via the VSOMEIP_CONFIGURATION env var.
        #":vsomeip.json": "etc/vsomeip.json",
        # someipd routing configuration, passed via --configuration.
        #"@score_someip_gateway//score/config:config_file": "etc/mw_someip_config.bin",
    },
    package_dir = "system",
)

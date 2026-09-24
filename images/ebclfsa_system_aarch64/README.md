# Ebclfsa System AArch64

This directory contains the build and system files for the Ebclfsa system image targeting the AArch64 architecture. The image includes the launch_manager, which triggers the watchdog and starts the cpp_supervised_app along with the control_daemon.

## Execution

Run it using

```bash
bazel run --lockfile_mode=error --config=eb-aarch64 //images/ebclfsa_system_aarch64:run
```

SSH into it using

```bash
ssh -p 2222 root@localhost
```

## Validation

The watchdog prints messages at startup / initialization and periodically during the system's operation.
Search in the console logs of the `bazel run` command for messages containing `Ebclfsa Watchdog:`.
After startup the watchdog prints every 1000 triggers its status, which happens roughly once every minute.

Validate that `launch_manager`, `cpp_supervised_app`, and `control_daemon` are all running by using commands like `ps aux` or `top` within the SSH session.

Or just run the ITF tests:

```bash
bazel test --config=eb-aarch64 //images/ebclfsa_system_aarch64/...
```

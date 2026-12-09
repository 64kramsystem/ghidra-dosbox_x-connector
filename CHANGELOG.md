# Changelog

## Unreleased

## 0.4.0
- Verify that the launched DOSBox-X owns both debug listeners before connecting. Start the Ghidra trace only after GDB has a target thread.

## 0.3.1
### Fixed

- Load Ghidra's bundled protobuf in GDB's embedded Python and check the selected GDB before starting DOSBox-X.

## 0.3.0
### Changed

- **Breaking:** require Ghidra 12.2 and JDK 25; build CI artifacts for that exact release.
- Document trace-database migration and the full Ghidra GDB TraceRMI integration test.


### Fixed

- Enable Java native access and configuration caching for extension builds, with a cache-safe dependency-copy task.

## 0.2.1
- Record only the current frame; GDB's flat x86 unwinder cannot reconstruct segmented DOS stacks.
- On GDB exit, terminate a stopped guest before automatic detach can resume it.

## 0.2.0
- Use the DOSBox-X remote-debug fork's default branch; remove the bundled emulator patch and its application helper.

## 0.1.3
- Run DOSBox-X without host video/audio and support booting raw hard-disk images with explicit geometry.

## 0.1.2
- Add loopback QMP floppy swapping for multi-disk guest workflows.

## 0.1.1
- Add a real-mode Ghidra GDB launcher and a pinned DOSBox-X remote-debug patch.
- Suppress the interactive guest-system warning during connector-managed shutdown.

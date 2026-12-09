# Ghidra DOSBox-X Connector

A small Ghidra debugger extension for 16-bit DOS targets. It launches a remote-debug-enabled DOSBox-X build, connects Ghidra's maintained GDB TraceRMI agent, and forces the trace language to `x86:LE:16:Real Mode`.

The extension deliberately contains no second debugger implementation. The
companion `dos-mcp` process owns DOSBox-X QMP automation; Ghidra owns registers,
memory, breakpoints, stepping, and the dynamic trace through its standard GDB
agent.

## Requirements

- Ghidra 12.2 and JDK 25
- GDB with embedded Python and the `i8086` architecture
- `lsof` for identifying the launched guest's debug listeners
- The [DOSBox-X remote-debug fork](https://github.com/64kramsystem/dosbox-x)

## Build DOSBox-X

Build the fork's default branch:

```sh
git clone https://github.com/64kramsystem/dosbox-x.git
cd dosbox-x
./build-debug-g3-sdl2 --enable-remotedebug
```

The executable is `src/dosbox-x`, with loopback-only GDB (`2159`) and QMP (`4444`) servers. The fork's remote-debug support derives from [lokkju/dosbox-x-remotedebug](https://github.com/lokkju/dosbox-x-remotedebug).

## Build and install the Ghidra extension

From the connector checkout:

```sh
GHIDRA_INSTALL_DIR=/path/to/ghidra ./gradlew buildExtension
```

The wrapper enables Java native access and Gradle's configuration cache by default.
Pass `--no-configuration-cache` to disable the cache for a build.

Install the zip from `dist/` through **File > Install Extensions**, then restart Ghidra. Choose **DOSBox-X DOS Debugger** and select the built `src/dosbox-x` executable. The launch dialog accepts an optional DOSBox-X config and either a bootable floppy or raw hard-disk image with explicit geometry.

The launcher runs DOSBox-X with dummy SDL video/audio, enables the debug servers
on loopback, selects the normal CPU core, and disables IPX, NE2000, serial and
parallel devices, host clipboard integration, host command execution, and
automatic host-directory mounts. It never mounts a host directory. The supplied
base configuration uses a 386 prefetch model; choose the historically appropriate
CPU in a separate guest config when the target requires another model.

Use disposable copies of writable disk images. Malware can modify every image
attached to the guest, and snapshots do not make an attached base image
immutable.

GPL-2.0-or-later.

Saved debugger traces from earlier Ghidra versions cannot be opened by 12.2; capture a new trace.

The full launcher/TraceRMI test is available in the sibling GhidraMCP-next checkout:
`python ../ghidra-mcp-next/tools/test_debugger_stacks.py --stack dos --ghidra "$GHIDRA_INSTALL_DIR"`.
It uses a disposable emulator and the Ghidra 12.2 GDB agent.

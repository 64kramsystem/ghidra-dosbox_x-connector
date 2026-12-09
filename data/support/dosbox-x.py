import os

import gdb


def stop_emulator(event):
    # A stopped guest must be killed before automatic detach could resume it.
    thread = gdb.selected_thread()
    if thread is not None and thread.is_stopped():
        with gdb.with_parameter('confirm', False):
            gdb.execute('kill')


gdb.events.gdb_exiting.connect(stop_emulator)


try:
    gdb.execute(f"target remote 127.0.0.1:{os.environ['DOSBOX_X_GDB_PORT']}")
    if gdb.selected_thread() is None:
        raise gdb.GdbError('DOSBox-X did not provide a target thread')
    gdb.execute(f"ghidra trace connect '{os.environ['GHIDRA_TRACE_RMI_ADDR']}'")
    gdb.execute('ghidra trace start')
    gdb.execute('ghidra trace sync-enable')
    gdb.execute('ghidra trace sync-synth-stopped')
    gdb.execute('set confirm on')
except (gdb.error, gdb.GdbError, KeyError) as error:
    gdb.write(f'DOSBox-X debugger startup failed: {error}\n', gdb.STDERR)
    gdb.execute('quit 1')

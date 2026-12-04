"""Renders a Quarto notebook written in Python to an HTML report beside it.

Usage: python render_notebook.py analysis/results.qmd

Quarto's own Jupyter engine starts a kernel that listens on local network ports. This script runs the
notebook itself, with a kernel that talks over unix sockets, and then lets Quarto turn the executed
notebook into HTML without running anything. No network port is opened, so the render also works
where a sandbox closes local ports. The notebook's code runs from the notebook's own folder, as it does
under Quarto. When a cell fails, the script prints the error and writes no report.

The script needs ipykernel, nbclient, nbformat and pyyaml in the Python environment, and Quarto on the PATH.
"""

import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path

import nbformat
from jupyter_core.paths import jupyter_runtime_dir
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError
from traitlets.config import Config

# A unix socket path longer than this cannot be bound on macOS, whose limit is 104 bytes.
MAX_SOCKET_PATH = 100


def fail(message: str) -> int:
    print(f"render_notebook: {message}", file=sys.stderr)
    return 1


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        return fail("give one notebook, as in: python render_notebook.py analysis/results.qmd")
    source = Path(argv[1]).resolve()
    if source.suffix != ".qmd" or not source.is_file():
        return fail(f"{argv[1]} is not a .qmd file that exists.")
    if shutil.which("quarto") is None:
        return fail("Quarto is not installed or not on the PATH.")

    runtime = Path(jupyter_runtime_dir())
    runtime.mkdir(parents=True, exist_ok=True)
    sockets = str(runtime / f"k{os.getpid()}")
    # The kernel adds a dash and a channel number to the prefix.
    if len(sockets.encode()) + 2 > MAX_SOCKET_PATH:
        return fail(f"the folder for the kernel's sockets is too deep ({runtime}). Set JUPYTER_RUNTIME_DIR to a short path.")

    work = source.with_suffix(".run.ipynb")
    leftovers = source.with_name(f"{source.stem}.run_files")
    report = source.with_suffix(".html")
    try:
        subprocess.run(["quarto", "convert", str(source), "--output", str(work)], check=True)
        notebook = nbformat.read(work, as_version=4)
        config = Config()
        config.KernelManager.transport = "ipc"
        config.KernelManager.ip = sockets
        kernel = notebook.metadata.get("kernelspec", {}).get("name") or "python3"
        client = NotebookClient(
            notebook,
            config=config,
            timeout=None,
            kernel_name=kernel,
            resources={"metadata": {"path": str(source.parent)}},
        )
        try:
            client.execute()
        except CellExecutionError as error:
            print(str(error), file=sys.stderr)
            return fail("a cell failed, so no report was written. The error is above.")
        nbformat.write(notebook, work)
        subprocess.run(["quarto", "render", str(work), "--to", "html"], check=True)
        os.replace(work.with_suffix(".html"), report)
    except subprocess.CalledProcessError as error:
        return fail(f"{error.cmd[0]} {error.cmd[1]} failed with exit code {error.returncode}.")
    finally:
        work.unlink(missing_ok=True)
        shutil.rmtree(leftovers, ignore_errors=True)
        for path in glob.glob(f"{glob.escape(sockets)}-*"):
            try:
                os.unlink(path)
            except OSError:
                pass
    print(f"Wrote {report}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

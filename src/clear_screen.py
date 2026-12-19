import os
import subprocess


def clear_screen() -> None:
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)

#!/usr/bin/env python3
"""Fail if the running Python environment differs from the pins exported from uv.lock.

CI installs the locked environment with PyTorch's CPU wheel instead of the CUDA build
the lock resolves (``scripts/ci-install-python.sh``). This check proves the result is
still the lockfile: every installed distribution must be pinned in the export at the
same version, where a local version label (``2.12.0+cpu``) matches its base version
(``2.12.0``), and no CUDA runtime package may be present.

Usage (inside the freshly installed virtualenv)::

    python scripts/check_env_lock.py <constraints.txt>

Exit 0 = environment matches the lock; 1 = it does not (each difference printed);
2 = bad invocation.
"""

from __future__ import annotations

import re
import sys
from importlib import metadata
from pathlib import Path

PIN_RE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)==([^\s;\\]+)")
# Distributions that exist only for GPU builds; the CPU install must not pull any.
CUDA_PREFIXES = ("nvidia-", "triton", "cuda-")


def normalize(name: str) -> str:
    """Normalize a distribution name (PEP 503).

    Parameters
    ----------
    name : str
        Distribution name as written in metadata or a requirements file.

    Returns
    -------
    str
        Lower-case name with runs of ``-``, ``_`` and ``.`` collapsed to ``-``.

    Examples
    --------
    >>> normalize("Stable_Baselines3")
    'stable-baselines3'
    """
    return re.sub(r"[-_.]+", "-", name).lower()


def base_version(version: str) -> str:
    """Strip a PEP 440 local version label.

    Parameters
    ----------
    version : str
        Installed version, possibly with a local label such as ``+cpu``.

    Returns
    -------
    str
        The public version, which is what ``uv export`` pins.

    Examples
    --------
    >>> base_version("2.12.0+cpu")
    '2.12.0'
    """
    return version.split("+", 1)[0]


def parse_pins(text: str) -> dict[str, str]:
    """Read ``name==version`` pins from ``uv export`` output.

    Parameters
    ----------
    text : str
        Requirements text. Comments, blank lines and non-pin lines are skipped, and
        environment markers after ``;`` are ignored.

    Returns
    -------
    dict[str, str]
        Normalized name mapped to its pinned version.

    Examples
    --------
    >>> parse_pins("torch==2.12.0 ; sys_platform == 'linux'\\n# c\\nNumPy==2.4.6\\n")
    {'torch': '2.12.0', 'numpy': '2.4.6'}
    """
    pins: dict[str, str] = {}
    for line in text.splitlines():
        match = PIN_RE.match(line.strip())
        if match:
            pins[normalize(match[1])] = match[2]
    return pins


def compare(installed: dict[str, str], pins: dict[str, str]) -> list[str]:
    """List every way an installed environment departs from the lock.

    Parameters
    ----------
    installed : dict[str, str]
        Normalized name mapped to installed version.
    pins : dict[str, str]
        Normalized name mapped to locked version (from :func:`parse_pins`).

    Returns
    -------
    list[str]
        One message per CUDA package, unlocked package or version mismatch, sorted by
        name; empty when the environment matches the lock.

    Examples
    --------
    >>> compare({"torch": "2.12.0+cpu"}, {"torch": "2.12.0"})
    []
    >>> compare({"numpy": "2.4.5", "rich": "14.0"}, {"numpy": "2.4.6"})
    ['numpy: installed 2.4.5, locked 2.4.6', 'rich==14.0 is installed but not in the lock']
    """
    problems: list[str] = []
    for name in sorted(installed):
        version = installed[name]
        if name.startswith(CUDA_PREFIXES):
            problems.append(
                f"{name}=={version} is a CUDA package; the CPU install must not pull it"
            )
        elif name not in pins:
            problems.append(f"{name}=={version} is installed but not in the lock")
        elif base_version(version) != pins[name]:
            problems.append(f"{name}: installed {version}, locked {pins[name]}")
    return problems


def installed_distributions() -> dict[str, str]:
    """Read the distributions installed for the running interpreter.

    Returns
    -------
    dict[str, str]
        Normalized name mapped to installed version.

    Examples
    --------
    >>> "pytest" in installed_distributions()
    True
    """
    return {normalize(d.metadata["Name"]): d.version for d in metadata.distributions()}


def main(argv: list[str]) -> int:
    """Compare this interpreter's distributions to an exported pin file.

    Parameters
    ----------
    argv : list[str]
        ``[program, constraints_path]``.

    Returns
    -------
    int
        0 when the environment matches the lock, 1 when it differs or the file holds
        no pins, 2 on a bad invocation.

    Examples
    --------
    >>> main(["check_env_lock.py"])
    2
    """
    if len(argv) != 2:
        print("usage: check_env_lock.py <constraints.txt>", file=sys.stderr)
        return 2
    pins = parse_pins(Path(argv[1]).read_text())
    if not pins:
        print(f"check_env_lock: no pins found in {argv[1]}", file=sys.stderr)
        return 1
    installed = installed_distributions()
    problems = compare(installed, pins)
    if problems:
        print(f"check_env_lock: {len(problems)} difference(s) from uv.lock", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1
    print(f"check_env_lock: ok ({len(installed)} distributions match uv.lock)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

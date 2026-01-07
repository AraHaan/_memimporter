#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""setup script for _memimporter.
"""
import platform
import sys
from importlib import machinery

from setuptools import setup
from setuptools.extension import Extension

if platform.system() != 'Windows':
    raise RuntimeError("This package requires Windows")

if sys.version_info < (3, 9):
    raise RuntimeError("This package requires Python 3.9 or later")

if 'MSC' in sys.version:
    python_dll_name = '\"python%d%d.dll\"' % sys.version_info[:2]
    python_dll_name_debug = '\"python%d%d_d.dll\"' % sys.version_info[:2]
    python_lib_name = "python%d%d" % sys.version_info[:2]
    python_lib_name_debug = "python%d%d_d" % sys.version_info[:2]
else:
    python_dll_name = '\"libpython%d.%d.dll\"' % sys.version_info[:2]
    python_dll_name_debug = '\"libpython%d.%d_d.dll\"' % sys.version_info[:2]
    python_lib_name = "libpython%d.%d" % sys.version_info[:2]
    python_lib_name_debug = "libpython%d.%d_d" % sys.version_info[:2]


def _is_debug_build():
    for ext in machinery.all_suffixes():
        if ext == "_d.pyd":
            return True
    return False


if _is_debug_build():
    macros = [("PYTHONDLL", python_dll_name_debug),
              ("_CRT_SECURE_NO_WARNINGS", '1')]
else:
    macros = [("PYTHONDLL", python_dll_name),
              ("_CRT_SECURE_NO_WARNINGS", '1'),]

macros.append(("Py_BUILD_CORE_MODULE", '1'))
macros.append(("STANDALONE", '1'))
_memimporter = Extension(
    "_memimporter",
    [
        "src/_memimporter/_memimporter.c",
        "src/_memimporter/MemoryModule.c",
        "src/_memimporter/MyLoadLibrary.c",
        "src/_memimporter/import_mini.c",
    ],
    libraries=["user32", "shell32", python_lib_name_debug if _is_debug_build() else python_lib_name],
    define_macros=macros
)

setup(
    name="memimporter",
    version = '0.1.0',
    description = "Import Python extensions from zip files",
    author = "AraHaan",
    maintainer = "AraHaan",
    license = "MIT/X11",
    setup_requires = ["wheel", "build"],
    platforms = "Windows",
    python_requires = '>=3.9',
    classifiers = [
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "License :: OSI Approved :: MIT License",
        "License :: OSI Approved :: Mozilla Public License 2.0 (MPL 2.0)",
        "Operating System :: Microsoft :: Windows",
        "Programming Language :: C",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Programming Language :: Python :: Implementation :: CPython",
        "Topic :: Software Development",
        "Topic :: Software Development :: Libraries",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Software Distribution",
        "Topic :: Utilities",
    ],
    ext_modules = [_memimporter],
)

"""
Setup script for Keyboard Merger
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="keyboard-merger",
    version="1.0.0",
    author="Your Name",
    description="Merge two Bluetooth keyboards into one virtual keyboard",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/keyboard_merger",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: System :: Hardware",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: Microsoft :: Windows",
    ],
    python_requires=">=3.7",
    install_requires=[
        "keyboard>=0.13.5",
        "pynput>=1.7.6",
        "pywin32>=305",
    ],
    entry_points={
        "console_scripts": [
            "keyboard-merger=keyboard_merger:main",
            "keyboard-merger-gui=keyboard_merger_gui:main",
        ],
    },
)

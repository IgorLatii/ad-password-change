
# AD Password Change

A lightweight Windows desktop utility for
self-service Active Directory password changes.

## Features

- Native Windows NetUserChangePassword API
- Simple Tkinter graphical interface
- Configurable Active Directory domain
- Password confirmation and input validation
- Background execution of password change requests
- No password persistence or application-level logging
- No additional backend server

## Requirements

- Microsoft Windows
- Python 3.10 or later with Tkinter
- Network connectivity to Active Directory
- A valid Active Directory user account

## Run

    python main.py

## Build

    python -m pip install -r requirements-dev.txt
    .\build.ps1

The executable is generated in the dist directory.

## Configuration

Create an optional config.json file:

    {
        "domain": "example.local"
    }

Place the configuration file next to the executable.

## Security

Passwords are processed in memory and passed to the
native Windows API. The application does not store
passwords on disk or write them to application logs.

Python does not guarantee secure memory erasure.

Network security depends on the underlying Windows
protocols and Active Directory configuration.

## Project status

Early functional prototype.

Domain-joined workstation testing has been performed.
Non-domain-joined workstation compatibility requires
further validation.

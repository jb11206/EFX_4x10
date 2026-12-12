# Worksheet 73: source restoration

The [source reader](w73-recipient-transport/README.md) reconstructs the inputs, not the conclusion of the proof. The two previously recorded SHA-256 values refer to different sets:

| Set | Regular files | SHA-256 |
|---|---:|---|
| [Transport roster](w73-recipient-transport/WIRE.json): 1,758 source members and the index | 1,759 | `fc17c32aca80d3c68fefae1f773d27a844bd1fdb40aaf48f14a0ff709bcad0c6` |
| [Restored inputs](w73-recipient-transport/recipient.py): the same roster plus the outer driver and type-10 selector | 1,761 | `6a4c060d7ac8776133da523298411de3379eb3f2504fedac4669406a89613489` |

The earlier restoration used a new directory and reopened all 1,761 files to compare them with the expected input list. No duplicate intermediate archive was needed. The [launcher](w73-recipient-transport/launch.py) also passed in `plan` mode with read-only inputs and no sockets. Planning checks the command and expected digest; it does not run the price checks, verify a Lean theorem or test the rest of the release.

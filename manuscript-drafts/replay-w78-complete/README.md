# W78 reader: complete at its original marked inlet

Run `python3 -I -B -S replay.py` in this directory. The wrapper checks and extracts the exact pinned source/hand/native-price bundle before launching its own driver with Python’s standard library and a C++17 compiler. No network, Lean or external solver is needed. The extraction requires a writable temporary directory. See INLET.md for the exact original hypotheses and 899-book proof structure, and RECEIPT.md for the clean run.

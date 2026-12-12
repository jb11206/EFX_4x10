# Eight pairs, a triangle, and minimum cover two

This module restores the mathematical reader and its sealed original evidence. The memory-bounded Graph 4 overlay leaves the original graph archive and input certificates unchanged. It reconstructs Graph 4's original W107 chart bank in separate processes.

Restore into a new directory:

    python3 -I -S -B check.py --overlay w107 --overlay-sha256 aa636f50e6f5dda77ee6390d4b61ea41e7d00b289b914afd26710265e20e25b6 --directory W65-reader

Read W65-reader/PROOF.md and W65-reader/G1-BINDING.md for the precise hypotheses. Run:

    cd W65-reader
    python3 -I -S -B replay.py

For a segmented replay on limited memory use --graph 1 through --graph 6, one at a time from the same sealed distribution. [The replay scope and negative controls](AUDIT.md) are documented separately. The restoration checks the layout and bytes; it does not itself run any mathematical checks. This is the conditional original-price minimum-cover-two proof, not an end-to-end Lean verification or the unconditional four-agent theorem.

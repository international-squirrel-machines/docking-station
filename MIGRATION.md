# Host scaffold migration

The pinned [source scaffold](https://github.com/squirelworks/international-squirrel-machines/tree/1e7f6c93bb9fa88a6060b67d5cb8532861da5914/docking-station) contains host-side Python and design notes. Physical link, dock hardware, power negotiation and enclosure remain open.

The standalone initial commit preserves the exact source directory as the repository root. CI checks both original file hashes and reproduces capability mapping, detach clearing and independent USB operation. Each successful run uploads `docking-station-host-parity` with the two revisions, per-file SHA-256 digests and the outputs produced from each checkout.

From this repository's root, with the original repository checked out at the pinned revision, run:

```sh
python3 -B .github/verify_host_scaffold.py /path/to/original/docking-station host-parity.json
```

The original portable-host reference is in the [laptop source README](https://github.com/squirelworks/international-squirrel-machines/blob/1e7f6c93bb9fa88a6060b67d5cb8532861da5914/laptop/README.md).

# bytebudget

Find files exceeding a byte limit in a directory tree. Symlinks are skipped. Exit code 1 means oversized files were found.

## Quick start

Use Python 3.10 or later from this directory. No dependencies are required.
The example output assumes a 1,250,000-byte photo in assets/.

```sh
python bytebudget.py . 1000000
```

Example output

```text
1250000  assets/photo.jpg
```

Run `python bytebudget.py --help` for options and `python -m unittest -v` for tests.

## Contributing

Include a minimal example and a regression test with fixes. Use synthetic data in issues.

Released under the MIT License.

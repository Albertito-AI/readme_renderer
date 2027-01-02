# Readme renderer · Reproducibility exercise

**A project description looks correct locally and loses formatting on publication. What changed?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/readme_renderer/tree/0b5ce9662db7da9b9d1fd304aa09a82e22f51242). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Match the file extension and declared content type, then compare heading and link output for the same short fixture.

**Boundary of the conclusion**
Rendered appearance alone cannot prove links or attributions are correct.

</details>

## Find the evidence

- [README.rst](https://github.com/Albertito-AI/readme_renderer/blob/0b5ce9662db7da9b9d1fd304aa09a82e22f51242/README.rst)
- [CHANGES.rst](https://github.com/Albertito-AI/readme_renderer/blob/0b5ce9662db7da9b9d1fd304aa09a82e22f51242/CHANGES.rst)
- [readme_renderer/rst.py](https://github.com/Albertito-AI/readme_renderer/blob/0b5ce9662db7da9b9d1fd304aa09a82e22f51242/readme_renderer/rst.py)
- [readme_renderer/__main__.py](https://github.com/Albertito-AI/readme_renderer/blob/0b5ce9662db7da9b9d1fd304aa09a82e22f51242/readme_renderer/__main__.py)

## Compare the workflow

Compare the decision above with the upstream project at a recorded revision.

Use [pypa/readme_renderer (upstream)](https://github.com/pypa/readme_renderer) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct decisions, number of manual lookups and time until the supporting record is found.
- **Scope** Compare the shared task only. A fork may add a companion that upstream does not supply.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
ebeb634795d88fa4752affa6aab712885a2d8c254cdf4736d542f3847ff904a8  README.rst
71c40a0bb673c52fff97cc8bdefc9a255cfd48925080fa441a34b7a204070713  CHANGES.rst
eacca7562f007aab4ab25a5a5411df04ba8e5aca623288a11ef19ed8c9e12df8  readme_renderer/rst.py
67f9617eeb22eca8ed92b92ce9765becda4ab1904e0ce94832f240e883925936  readme_renderer/__main__.py
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.

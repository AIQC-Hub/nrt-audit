# nrt-audit

Open tools to audit the near real time (NRT) quality control (QC) flags of in
situ ocean profiles, from the distributed files alone.

**Site:** <https://aiqc-hub.github.io/nrt-audit/>

nrt-audit is a suite of four tools, each a separate project with its own
releases and DOI. This repository holds no code: it is the site that shows how
the tools fit together, how to install them and how to run them, and the
release that names which version of each tool belongs to the suite, so the
four can be cited once.

| Tool | What it does | Version |
| --- | --- | --- |
| [ctddump](https://github.com/AIQC-Hub/ctddump) | Converts the NetCDF files of the Copernicus Marine in situ products to Parquet, merges them, and removes unusable and duplicate profiles | 0.37.2 |
| [seastamp](https://github.com/AIQC-Hub/seastamp) | Stamps every position with the sea floor depth (GEBCO) and other sea attributes | 0.19.1 |
| [nrtqclib](https://github.com/AIQC-Hub/nrtqclib) | Runs the automated NRT QC tests on temperature and salinity | 0.1.7 |
| [nrtqc-diff](https://github.com/AIQC-Hub/nrtqc-diff) | Compares the distributed flags with nrtqclib's, as a dashboard and as tables and figures | 0.18.0 |

## Citing

Cite the release of nrt-audit you used (see `CITATION.cff`, or GitHub's "Cite
this repository"). Its DOI is assigned on Zenodo at the first release.

## The site

A [Quarto](https://quarto.org) website:

| File | Page |
| --- | --- |
| `index.qmd` | Overview: the tools, how they fit together, example outputs |
| `install.qmd` | Installing each tool at the bundled version |
| `example.qmd` | The Baltic NRT product, from its NetCDF files to the flag differences |
| `cite.qmd` | How to cite, and the versions and DOIs of this release |

```bash
quarto preview    # while editing
quarto render     # into _site/
```

`.github/workflows/publish.yml` renders the site and deploys it to GitHub
Pages on every push to `main`.

## Releasing

A release names one version of each tool. To make one:

1. Set the versions, dates and DOIs in `_variables.yml` (the pages),
   `CITATION.cff` (`version`, `date-released`, `references`) and
   `.zenodo.json` (the description and `related_identifiers`), and the
   versions in the table above. A tool's version DOI is on its Zenodo record.
2. Add the release to `CHANGELOG.md`.
3. Tag it (`v1.0.0`) on `main` and make a GitHub release of the tag. Zenodo
   archives it and assigns its DOI. On the first release, enable the
   repository in Zenodo's GitHub settings beforehand, then add the concept DOI
   to `CITATION.cff` and `cite.qmd`.

## License

MIT. See `LICENSE`.

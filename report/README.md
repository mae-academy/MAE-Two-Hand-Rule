# report/

This folder holds the **final audited PDF** of the report.

**Status: TODO – pending release.** No final audited PDF is committed yet.

## How to add it

1. Finish every blocking item in [`../ASSIST.md`](../ASSIST.md) (pre-release checklist).
2. Export the PDF and name it exactly:

   `MAE_Two_Hand_Rule_Report.pdf`

   For a later edition use `MAE_Two_Hand_Rule_Report_2nd_Edition.pdf` and keep the first edition.
3. Re-run `python3 scripts/verify_kinematics.py` and confirm it passes.
4. Record a checksum next to the file:

   ```bash
   shasum -a 256 report/MAE_Two_Hand_Rule_Report.pdf > report/SHA256SUMS.txt
   ```
5. Tag the release, mint the DOI (e.g. Zenodo), then update `CITATION.cff` and `README.md`.

Do not commit draft PDFs under the final name, and do not commit any file whose
third-party content (e.g. illustrations) lacks cleared redistribution rights.
All materials here are covered by [`../LICENSE`](../LICENSE) (All Rights Reserved).

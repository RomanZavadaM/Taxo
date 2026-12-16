# Document storage and AI classification

<!-- TAXO_RELEASE_STATE_START -->
> **[Stable release 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Previous release 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

The last report path is available while its window remains open. Reopening does not add a catalog entry. Save the file in a folder included in your backups. Back up your workspace before upgrading. The database schema is unchanged and no migration is required.

Taxo uses one logical document catalog over several source-owned stores; it does not move all files into one physical folder or one new database.

## Source ownership
Current source families include PaperDocuments/DocumentVault, orders, correspondence, employee documents, vehicle documents, tachograph scans, STOIR event documents and STOIR repair-request documents. Stable Taxo IDs identify records; matching only by names is not sufficient.

**Open selected** opens the verified file. **Go to source** opens the owning module and exact record. Logical “My folders” membership stores references, not duplicate bytes.

## Integrity
Managed copies should retain source information where relevant, file size and SHA-256. A non-empty path is not proof that bytes still exist. Archive actions do not silently delete managed copies.

## AI/OCR rule
The allowed workflow is:
1. ANALYZE;
2. PROPOSE;
3. REVIEW;
4. explicit user APPLY.

Automatic APPLY, silent duplicate merge, silent metadata overwrite and automatic physical file resorting are disabled.

## Backup
Full workspace backup/restore must include all managed source families and verify their files. Generated Output remains a separate output area unless a domain explicitly adopts a generated document as a source-owned record.

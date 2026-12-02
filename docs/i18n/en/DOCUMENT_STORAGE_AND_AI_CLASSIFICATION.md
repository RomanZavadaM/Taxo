# Document storage and AI classification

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

# askquill.to/roam

Public garden. Pointer: https://askquill.to/roam

This directory is the **send mill**, not the store. House org stays in `/srv/org`.

## Bake

```bash
python3 mint-public-roam-db.py
```

1. Walk `/srv/org/**/*_reciprocity*.org`
2. **Stage** those files here (basename) so GitHub Pages can see them
3. Mint `org-roam.db` from this directory
4. Commit the staged atom + db + push — ikoamu publishes

Staging a `_reciprocity` file is the send. It is not xeroxing the lattice.
Passports, the minute, untagged Pontypool do not leave.

No House runner. Ubuntu still cannot see `/srv/org`. That’s why we stage.

## Filenames

Denote stems carry the flags:

- `public` / `private`
- `external` / `internal`
- `reciprocity` — **required** to leave the House via this baker
- `seed` / `law` / `live` / `draft`

## IDs

UUIDs come from `org-id-get-create` on the House file. Never stamp `:ID:` by hand.

## See

- Engine 9E Pontypool: `/srv/org/9--knowledge-wisdom__epistemics/9E--pontypool__epistemic_reciprocity/README.org`
- Engine 11 Representer: `/srv/org/1--mind-body__psychosomatics/11--representer__psychosomatics_integrity/README.org`

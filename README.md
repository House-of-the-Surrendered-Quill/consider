# askquill.to/roam

Public garden. Pointer: https://askquill.to/roam

This directory is the **baker**, not the store. Do not copy House org here.

## Bake

Source of truth: `/srv/org`

Ingest any `.org` whose **filename** contains `_reciprocity`.
Pontypool (Engine 9E) is the pool those atoms live in.

```bash
python3 mint-public-roam-db.py
```

Walks `/srv/org/**/*_reciprocity*.org`, plus any legacy `*.org` already
in this folder (old send copies). Mints `org-roam.db`. Does **not**
read `/srv/org/roam.db`. Does **not** copy files into this tree.

`ikoamu/publish-org-roam-ui` consumes the db. GitHub Pages cannot see
`/srv/org`. Until a House runner exists, Pages only renders files that
already live in this repo. Mint on the House.

## Filenames

Denote stems carry the flags:

- `public` / `private`
- `external` / `internal`
- `reciprocity` — **required** to leave the House via this baker
- `seed` / `law` / `live` / `draft`

Pontypool without `_reciprocity` stays in the pool.

## IDs

UUIDs come from `org-id-get-create` on the House file. Never stamp `:ID:` by hand.

## See

- Engine 9E Pontypool: `/srv/org/9--knowledge-wisdom__epistemics/9E--pontypool__epistemic_reciprocity/README.org`
- Engine 11 Representer: `/srv/org/1--mind-body__psychosomatics/11--representer__psychosomatics_integrity/README.org`

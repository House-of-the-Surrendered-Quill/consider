# askquill.to/roam

Public garden. Pointer: https://askquill.to/roam

This directory is its own mill. `org-roam.db` here is **separate** from `/srv/org`.
GitHub Pages mints from **this folder**. It does not see the House.

## Publish

Put the `.org` in this directory. Header required:

```
#+PUBLIC: t
```

Then:

```bash
python3 mint-public-roam-db.py
git add -A && git commit && git push
```

Without `#+PUBLIC: t` the file can sit in git and still render nothing.

House stem `_reciprocity` is a different flag (Pontypool / lattice). Pages does not read it.

## IDs

UUIDs from `org-id-get-create`. Never stamp `:ID:` by hand.

## See

- Engine 9E Pontypool: `/srv/org/9--knowledge-wisdom__epistemics/9E--pontypool__epistemic_reciprocity/README.org`

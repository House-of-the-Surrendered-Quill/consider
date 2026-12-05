# askquill.to/consider

ask quill to consider.

Public garden. This mill is **this directory**, not `/srv/org`.

Tweet:

https://askquill.to/consider/affective-dent

## Publish

Header on the `.org`:

```
#+PUBLIC: t
#+SLUG: affective-dent
```

(`#+ATOM:` is the fallback slug.)

```bash
python3 bake-consider.py   # local look at ./site
git add -A && git commit && git push
```

GitHub Action bakes `site/<slug>/index.html` and deploys Pages.

`#+PUBLIC: t` is the render gate. House `_reciprocity` is a different flag.

## See

- Engine 9E Pontypool: `/srv/org/9--knowledge-wisdom__epistemics/9E--pontypool__epistemic_reciprocity/README.org`

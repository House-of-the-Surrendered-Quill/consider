# askquill.to/consider

ask quill to consider.

`/consider/` is **org-roam-ui**. The graph.
`/consider/<slug>/` is the tweet door.

https://askquill.to/consider/affective-dent

This mill is **this directory**. Pages does not see `/srv/org`.

## Publish

```
#+PUBLIC: t
#+SLUG: affective-dent
```

Then:

```bash
python3 mint-public-roam-db.py
git add -A && git commit && git push
```

Action builds org-roam-ui, then copies `site/<slug>/` *into* that outbox.
It does not replace the graph’s `index.html`.

`#+PUBLIC: t` is the roam render gate. `#+SLUG:` is the sentence.
House `_reciprocity` is a different flag.

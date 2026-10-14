# NUS Quantitative Research Society website

This directory is a self-contained static website for QRS@NUS. It intentionally
contains no NTU project, event, publication, or member records.

Serve this directory from its root when previewing it locally:

```sh
python3 -m http.server 8765 --directory Website
```

Replace the contact details and placeholder content in `data/site.json` and the
page files before publishing. The site uses the visual language of the QRS
website, but it does not depend on files outside this directory.

# Lab website — Laboratory of Quantitative Systems Pharmacology

A plain, fast website. All the text lives in a few easy files in **`content/`**.
You edit a file, save (commit) it, and the site updates itself about a minute later.
No WordPress, no logins besides GitHub, no plugins to update.

## Where things are

| To change…                              | Edit this file                    |
|-----------------------------------------|-----------------------------------|
| News                                    | `content/news.yml`                |
| Publications                            | `content/publications.yml`        |
| Students, faculty, alumni, collaborators| `content/members.yml`             |
| Welcome text on the home page           | `content/pages/home.md`           |
| Research descriptions + home page cards | `content/pages/research.md`       |
| PI profile                              | `content/pages/pi.md`             |
| Join us / contact text                  | `content/pages/contact.md`        |
| Lab name, address, menu, bold author names | `content/site.yml`             |
| Photos and images                       | `static/img/` (people → `static/img/people/`, news → `static/img/news/`) |
| Colours and fonts                       | `static/css/style.css` (top of file) |

Every file starts with a comment that shows exactly what to type.

## Everyday edits (in the browser, nothing to install)

1. Open the repository on github.com and click the file, e.g. `content/news.yml`.
2. Click the ✏️ pencil icon.
3. Copy an existing entry, paste it, change the text.
4. Click **Commit changes**.
5. Wait about a minute and reload the website. (Progress is visible in the **Actions** tab.)

**Adding a photo:** open `static/img/people/`, click **Add file → Upload files**, upload
e.g. `jun-seok-cha.jpg`, then add `photo: jun-seok-cha.jpg` to that person in `content/members.yml`.
Square-ish photos of about 400×400 px look best.

**If the site doesn't update**, open the **Actions** tab: a red ✗ means the last edit had a typo.
Click it to see the message, which names the file and line. The most common causes in `.yml` files:
- indentation changed (use spaces, never tabs, and line up with the entry above);
- a title containing `: ` must be wrapped in quotes: `title: 'Phage therapy: a review'`.
The old version of the site stays online until the problem is fixed.

## Markdown in a nutshell (for `.md` files and news text)

```
## Heading            **bold**     *italic*
[link text](https://example.com)
- bullet item
![image description](/img/picture.jpg)
```

## Previewing on your own computer (optional)

```
pip install -r requirements.txt
python build.py --serve          # then open http://localhost:8000
```
The preview rebuilds whenever you save a file.

## Adding a whole new page

Create `content/pages/teaching.md`:
```
---
title: Teaching
permalink: /teaching/
---
Text in Markdown…
```
Then add `- { title: Teaching, url: /teaching/ }` under `nav:` in `content/site.yml`.

## How it works (for whoever maintains it next)

`build.py` (≈200 lines of Python) reads `content/`, fills in the HTML templates in `templates/`,
copies `static/`, and writes the finished site to `_site/`. GitHub Actions
(`.github/workflows/deploy.yml`) runs it on every push to `main` and publishes `_site/` to GitHub Pages.
Old WordPress addresses (e.g. `/members/`) redirect to the new pages; see `redirects:` in `content/site.yml`.

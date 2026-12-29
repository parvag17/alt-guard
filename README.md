
# AltGuard 🛡️

**A simple HTML accessibility checker that detects images missing alternative text (alt attributes).**

AltGuard helps developers identify images that may be inaccessible to people using screen readers.

## 🚀 Features

- Scans HTML and HTM files.
- Detects images missing alt attributes.
- Reports the file name and line number of each issue.
- Provides suggestions to fix accessibility issues.
- Supports scanning nested folders.
- Includes automated tests.

## 🛠️ Built With

- Python
- HTML Parser
- GitHub Codespaces
- Chainguard configuration

## 📂 Project Structure

```text
alt-guard/
├── alt-guard/
│   ├── __init__.py
│   └── check.py
├── site/
│   └── index.html
├── tests/
│   └── test_altguard.py
├── .chainguard/
│   └── ci.yaml
├── README.md
└── LICENSE
```

## 💻 How to Run

Clone the repository:

```bash
git clone https://github.com/parvag17/alt-guard.git
cd alt-guard
```

Run AltGuard:

```bash
python3 alt-guard/check.py site
```

Run automated tests:

```bash
python3 -m unittest discover -s tests -v
```

## 📋 Example

Input:

```html
<img src="cat.jpg">
```

AltGuard reports:

```text
ERROR: Image is missing alt text.
```

Corrected HTML:

```html
<img src="cat.jpg" alt="A cat sitting on a sofa">
```

## 🎯 Project Goal

AltGuard aims to make basic web accessibility checks easier for developers by identifying images that lack alternative text.

## 👤 Author

* *Parv Agarwal*
  * GitHub: [@parvag17](https://github.com/parvag17)

---

**AltGuard — Building a more accessible web, one image at a time.**

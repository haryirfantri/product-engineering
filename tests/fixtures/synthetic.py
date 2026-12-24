"""Disposable inputs. All names below refer to synthetic data."""
NAMES = ("product-engineering", "domain-modeling", "test-driven-development",
         "systematic-debugging", "code-review-and-quality", "verification-before-completion")
COMMON = ["scope", "orchestration", "handoff", "verification"]


def generate(root):
    rows = []

    def add(key, dest, requires=(), data=None, kind="resource"):
        path = root / (key + ".txt")
        path.write_text(data or f"Fixture {key}\n")
        rows.append(dict(id=key, source=path.name, destination=dest,
                         ownership="synthetic", requires=list(requires), kind=kind))

    add("notice", "licenses/fixture.txt", kind="notice")
    for key in COMMON + ["review", "test-first"]:
        add(key, f"references/shared/{key}.md",
            ["review"] if key == "test-first" else [])
    add("private", "references/debug.md", data="Synthetic diagnostic\n")
    add("helper", "references/helper.txt", ["private"], "READ references/debug.md\n")
    for i, name in enumerate(NAMES):
        deps = COMMON + (["test-first"] if i in (0, 2, 3) else ["review"] if i == 4 else [])
        if i == 3:
            deps += ["helper", "review"]  # diamond via test-first
        links = "".join(f"[{r['id']}]({r['destination']})\n" for r in rows if r["id"] in deps)
        add(name, "SKILL.md", deps, "# Synthetic " + name + "\n" + links, "entry")
        rows[-1].update(notices=["notice"], consult=[NAMES[(i+1) % 6]], capabilities=["runner"])
    return rows

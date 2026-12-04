---
chinese: 版本控制 (bǎnběn kòngzhì)
aliases:
  - 版本控制
prerequisites:
  - "[[Hash Tables]]"
  - "[[Searching]]"
  - "[[Graphs]]"
  - "[[Program Development Life Cycle and Testing]]"
  - "[[Anatomy of a Tech Stack]]"
leads_to: []
tags:
  - subject/computer-science
  - domain/software-engineering
  - level/A-Level
  - level/IB
  - level/university
  - level/enrichment
  - type/deep
  - type/concept
  - type/algorithm
  - type/hands-on
  - type/visual-tool
  - notation/git-commands
  - notation/commit-graph
  - misconception/git-stores-diffs
  - misconception/a-branch-is-a-copy
  - misconception/commit-means-uploaded
  - misconception/git-is-github
  - misconception/a-conflict-is-a-mistake
  - misconception/deleting-a-commit-unleaks-a-secret
---

# Version Control 版本控制

> You can, of course, do it like this:
>
> ```
> 实验报告.docx
> 实验报告2.docx
> 实验报告final.docx
> 实验报告final2.docx
> 实验报告最终版.docx
> 实验报告最终版真的不改了.docx
> ```
>
> *Lab report, lab report 2, lab report final, lab report final 2, lab report FINAL VERSION, lab report FINAL VERSION I REALLY AM NOT CHANGING IT.* Almost everyone has made this folder. It is a version control system, and a bad one. Take it apart, ask what each file name was trying to do, and you arrive at the tool that does those jobs properly: git, which runs almost all of the world's software, and which turns out to be a few small ideas you already own.

## What this is for

Every program you write past a weekend has a history, and usually more than one author. You will want to know what changed, go back to the version that worked, find the change that broke it, and combine your work with a partner's without emailing files. The syllabus teaches the program development life cycle ([[Program Development Life Cycle and Testing]]) and the stack a program runs on ([[Anatomy of a Tech Stack]]), and both assume a push to a repository without saying what one is. Here it is, from the bytes up. Three ideas from earlier cards do almost all the work: **hashing** ([[Hash Tables]]) names every file by its contents; a **graph** ([[Graphs]]) records which version came from which; and **binary search** ([[Searching]]) finds the change that broke the program. Every claim below was run for real: a from-scratch object store that real git accepts, a three-way merge checked against git's own, and bisect timed on histories of up to 4096 commits.

## Definition

### Formal

A **version control system** records a project as a sequence of **snapshots** called **commits**. Each commit holds the complete state of every tracked file, plus its author, time, message and the identity of the commit or commits it came from (its **parents**). The commits form a **directed acyclic graph**: arrows point from each commit to its parents, and no chain of arrows returns to where it started. A **branch** is a movable name that points at one commit; **HEAD** names the branch you are working on. A **merge** creates a commit with two parents, combining two lines of work by comparing each with their last shared commit, the **merge base**. In git, every stored object (file contents, folder listing, commit) is named by a cryptographic hash of its own bytes.

### Intuitive

Stop asking the file name to remember things. Keep one file called `report.md`. Each time you finish a step, take a photograph of the whole folder and write on the back who took it, when, why, and which photograph came before. The newest version is the last photograph; any old one is a photograph you can step back into; what changed between two of them is something a computer can work out by comparing the photographs. Two people can each take their own sequence of photographs starting from the same one, and a merge is the careful act of combining two sequences into one picture.

### 中文锚点 (Chinese Anchor)

几乎每个人的文件夹里都有过这样一串：实验报告.docx、实验报告2.docx、实验报告final.docx、实验报告final2.docx、实验报告最终版.docx、实验报告最终版真的不改了.docx。这些文件名同时在干三件事：告诉你哪一版最新，把旧版留着当退路，提醒你改过什么。结果三件事都没干好：只要再改一次，“最终版”就不再是最终版；final 和 final2 到底差在哪儿，文件名一个字也没说。版本控制把这三件事从文件名手里接了过来。每完成一步，它就给整个文件夹拍一张“快照”，记下是谁、什么时候、为什么改，还记住这张快照的上一张是哪一张。文件始终只叫一个名字，历史另外存放在一旁。于是，“最新版”就是最后一张快照；任何旧版本，一条命令就能找回；两张快照之间改了什么，由电脑比较出来，不用靠你记。

## Notation

| Term or command | What it means | The file-name version it replaces |
|---|---|---|
| **repository** (repo) | the project folder plus its hidden history, `.git/` | the folder of `.docx` copies |
| **commit** | one snapshot of every file, with author, time, message and parent | saving `final2.docx` |
| **hash** (commit ID) | 40 hex digits naming an object by its contents, shortened to 7 for reading: `2bedc86` | the word "final" |
| **branch** | a movable name pointing at one commit: `main`, `partner` | "my copy" and "your copy" |
| **HEAD** | the branch you are on now | the file you have open |
| **merge base** | the last commit two branches share | the version you both started from |
| `git add` / `git commit -m "…"` | choose what goes in the next snapshot / take it | "Save As…" |
| `git log` / `git diff A B` | list the history / show what changed between two snapshots | opening files side by side |
| `git switch -c name` / `git merge name` | start a branch / combine its work into yours | emailing a copy / combining copies by hand |
| `git bisect` | binary-search the history for the commit that broke something | opening every old copy in turn |

> [!warning] Arrows point backwards
> In every commit graph below, and in git itself, arrows go from a commit to its **parent**: from the newer to the older. A commit can name its parent because the parent already exists; it cannot name its children, which do not exist yet. Read the graph right to left for history, left to right for time.

## Part I — Five questions a file name cannot answer

Read the folder of copies the way a detective reads a scene: what was each name trying to do?

1. **Which one is newest?** "final" was true when it was typed. The next edit made it false, and the name could not change with it. *Version control:* the newest is the commit the branch points to, which moves by itself.
2. **What changed between two versions?** Nothing in `final2.docx` says. You open both and stare. *Version control:* `git diff` computes it, line by line, because both snapshots are stored exactly.
3. **Why did it change?** The file name has no room for a reason. *Version control:* every commit carries a message: "Add the measurements", "Explain the period".
4. **What happens when two people edit?** Your partner emails `实验报告final2.docx` back, and now there are two different files with the same name, and someone combines them by hand, losing an edit. *Version control:* each person commits on a branch; a merge combines them and stops to ask only where both edited the same lines.
5. **Can I go back to the one that worked?** Only if you kept it, and only if you can tell which one it was. *Version control:* every commit is kept, and `git bisect` finds the first bad one in a handful of tests.

What follows builds the machine that answers all five, starting with what it actually keeps on disk.

## Part II — What git stores: three kinds of object, named by their contents

Git keeps everything as **objects** in `.git/objects/`, and there are three kinds that matter:

- a **blob** holds the bytes of one file, and nothing else, not even its name;
- a **tree** is a folder listing: for each entry a name, a type and the ID of a blob or another tree;
- a **commit** names one tree (the snapshot of the whole project), its parent commits, the author and committer with times, and the message.

Every object is named by its **SHA-1 hash**: git writes a short header (the kind, a space, the length in bytes, a zero byte), adds the contents, and hashes the lot. That is all a commit ID is.

```python
import hashlib

def object_id(kind, data):
    """git's name for any object: SHA-1 of a short header, a zero byte, then the bytes."""
    return hashlib.sha1(f"{kind} {len(data)}".encode() + b"\0" + data).hexdigest()

print(object_id("blob", b"hello\n"))   # ce013625030ba8dba906f756967f9e9ca394464a
```

Run `echo hello | git hash-object --stdin` on any computer in the world and you get `ce01362…` too. Here is a real commit, printed by `git cat-file -p`, and the tree it names:

```
tree 01a2b528ba08256ce5100ea01d464817847fd855
parent 635b9856ef98909cf2e830dd2f6709595af32ef0
author Lin Wei <lin@example.com> 1790003600 +0800
committer Lin Wei <lin@example.com> 1790003600 +0800

Add the measurements
```

```
100644 blob e1a19f3530a288430491b17cd6db587c674f6c43	data.csv
040000 tree 8b2d0f2cc8def5f1439620e2f7cdeb055cf2f330	figures
100644 blob c30147b2558570ad454901dba907bd0af1b18d79	report.md
```

The lab `version-control-lab.py` (part A) writes these objects from scratch, about forty lines of Python with `hashlib` and `zlib`, straight into a fresh `.git/objects/`. Real git then reads them: `git fsck --strict` finds nothing wrong, `git log` lists the three commits, and when the same three commits are made with git itself the IDs are **identical, byte for byte**. Git's storage model is that small.

![[version-control-objects.svg]]

**Why name things by their contents?** Three consequences fall out at once, and they are the whole design.

**1. Unchanged files cost nothing.** If `data.csv` did not change between two commits, its bytes are the same, so its hash is the same, so it is the same object: the new tree simply points at it again. In the figure, the second and third snapshots share one `data.csv` blob, and all three share the `figures/` folder. The lab measured it at scale: 50 files, 100 commits, each commit editing one file.

| Storage | What is kept | Size |
|---|---|---|
| a folder of full copies | 5000 files | 5.08 MB |
| git, loose objects | 149 blobs (50 first versions + 99 edits), 100 trees, 100 commits = 349 objects | 153 kB |
| git, after `git gc` packs them | the same 349 objects, near-duplicates stored as differences | 27 kB |

**2. Identical content is recognised everywhere.** The blob for `# Pendulum lab` and one line of method has the ID `22ba757…` in the figure above and again in a separate repository made by hand with ordinary git commands, because the ID depends only on the bytes. Two computers comparing histories never need to send a file the other already has: they compare names.

**3. The past cannot be changed quietly.** A commit's bytes include its parent's ID, so a commit's ID depends on its parent's, which depends on its parent's, all the way back. Change one byte anywhere in the past and every ID after it changes. The lab added one full stop to the message of the oldest of ten commits: **10 of 10 IDs changed**. This is the same hash chain that makes a blockchain tamper-evident ([[Digital Currency and Blockchain]]), used for a humbler job: if your copy of a project and mine end at the same commit ID, our entire histories are identical, and checking that costs one comparison of 40 characters.

> [!info] Beyond syllabus — when SHA-1 broke
> Recall that a cryptographic hash is only useful if nobody can find two inputs with the same digest. In February 2017 researchers at CWI Amsterdam and Google published the first practical SHA-1 collision: two different PDF files with the same hash. Within three months git 2.13 switched to a collision-detecting SHA-1, which rejects input built the way such collisions are built; git 2.29 (2020) added an optional SHA-256 format, planned to become the default in git 3.0. Notice what the collision attacked: not the idea of naming by contents, but one particular hash function. The design survives by swapping the function.

## Part III — A commit is a snapshot; a branch is a pointer

Because each commit names a whole tree, **a commit is a snapshot, not a change**. "What changed" is never stored; it is computed when you ask, by comparing two trees. Comparing them is fast for the same reason storage is cheap: wherever two trees point at the same object ID, git knows without looking that the whole subtree is identical, and skips it.

A **branch** is even smaller. It is a text file in `.git/refs/heads/` containing one commit ID and a newline: **41 bytes**, measured. Making a branch writes one such file; committing on a branch rewrites that file to hold the new commit's ID, so the name moves forward by itself, which is exactly what the word "final" could never do. **HEAD** is one more small file, `ref: refs/heads/main`, saying which branch you are on.

![[version-control-branches.mp4]]

The video plays the whole story with real hashes, each computed by the lab's object store: two commits on `main`, a branch `partner` created as a second label on the same commit, work on both lines, a merge with two parents, and finally one full stop changed in the oldest message, after which every name in the graph turns red and changes.

Here is the same history made with real git commands in a scratch folder, and drawn by `git log --oneline --graph` (your IDs will differ, because a commit includes the time it was made):

```
*   d7be122 Merge partner
|\
| * 42e71b3 Name the timer
* | e7f88c9 Add a conclusion
|/
* feba9bf Add the result
* 54bb6ea First draft
```

Two lines of work left `feba9bf` and met again at `d7be122`. That meeting is the hard part.

## Part IV — Merging: why git needs the merge base

Your report and your partner's copy now differ at one line. Yours says `T = 1.27 s (+/- 0.02 s)`; theirs says `T = 1.27 s`. Which should the merged file keep?

**Comparing the two copies cannot tell you.** Either you added the uncertainty, in which case keep it, or your partner deleted it, in which case drop it. The two copies look the same in both stories. The missing information is **what the line said before either of you touched it**, and that is precisely what the merge base holds. Git finds it in the commit graph (the latest commit that is an ancestor of both branch tips) and compares each side with it, region by region:

![[version-control-merge.svg]]

The rule is short enough to write as code. Walk through the base; wherever a base line survives unchanged on both sides, copy it; between two such lines is a **chunk**, decided by the table.

```python
def merge3(base, ours, theirs):
    """diff3: walk the base; where a base line survives unchanged on both sides, copy it.
    Between two such lines is a chunk. Changed on one side only: take that side.
    Same change on both: take it. Different changes: conflict."""
    mo, mt = matches(base, ours), matches(base, theirs)   # base line -> its line in each side
    out, conflicts = [], 0
    i = io = it = 0
    while True:
        j = next((j for j in range(i, len(base)) if j in mo and j in mt and mo[j] >= io and mt[j] >= it), None)
        if j == i and mo[j] == io and mt[j] == it:            # stable: unchanged everywhere
            out.append(base[i]); i, io, it = i + 1, io + 1, it + 1
            continue
        jb, jo, jt = (len(base), len(ours), len(theirs)) if j is None else (j, mo[j], mt[j])
        b, o, t = base[i:jb], ours[io:jo], theirs[it:jt]
        if o == b:
            out += t                                          # only theirs changed it
        elif t == b or o == t:
            out += o                                          # only ours, or both the same
        else:
            conflicts += 1
            out += ["<<<<<<< ours"] + o + ["======="] + t + [">>>>>>> theirs"]
        if j is None:
            return out, conflicts
        i, io, it = jb, jo, jt
```

(`matches` pairs up the lines two versions have in common, using Python's `difflib`; it is in the lab.) Against `git merge-file` on 400 random pairs of edits, this function agreed with git on whether to conflict **400 times out of 400**, and in the 240 merges that were clean, its output was identical to git's every time. Git's real merge machinery adds refinements (a faster diff, renamed files, histories with several candidate bases), but the decision at its heart is this table.

Two real merges of the lab report, run with `git merge`. **Different lines, a clean merge.** You added the uncertainty and the divide-by-ten; your partner rewrote the conclusion. Git reports `Merge made by the 'ort' strategy.` and the file contains all three edits.

**The same line, a conflict.** You added the uncertainty to the result; your partner corrected the value to 1.29 s. Git stops with `CONFLICT (content): Merge conflict in report.md` and writes both versions into the file between markers:

```
<<<<<<< HEAD
Result: T = 1.27 s (+/- 0.02 s) at 40 cm.
=======
Result: T = 1.29 s at 40 cm.
>>>>>>> partner
```

This is git declining to guess, which is the correct behaviour: only a person knows that the right answer is probably `T = 1.29 s (+/- 0.02 s)`, both edits at once. You edit the file to say that, delete the markers, and commit; that commit is the merge.

## Part V — Bisect: binary search on time

The program worked in September and is broken now, and there are a thousand commits in between. Every commit is a complete snapshot, so you can check out any one of them and test it, and somewhere in the history the answer flips from *works* to *broken* exactly once. That is a sorted list of yes/no answers, which is everything binary search needs ([[Searching]]): test the middle, throw away the half that cannot contain the first bad commit, repeat.

`git bisect run` automates it: give it a good commit, a bad one and a test command, and it checks out, tests and halves until one commit is left. The lab hid one bad commit at a random place in histories of 16 to 4096 commits, six times per size:

![[version-control-bisect.svg]]

Every search found the right commit, and every one took exactly $\log_2 n$ tests: 4 tests for 16 commits, 12 for 4096. Testing one commit at a time could take 4095. The right-hand panel replays one real search: the grey bar is where the bug can still be, and it halves with every test until only commit 813 is left.

## Part VI — Distributed: every copy is the whole thing

`git clone` copies the **entire** repository: every object and every commit, not just the latest files. There is no master copy that the others depend on; a server such as GitHub holds one more clone, which a team agrees to treat as the meeting point. Two consequences:

- **Working offline is normal.** Commit, branch, diff, merge, bisect: all of it runs on your own copy, with no network.
- **Synchronising is a conversation about names.** `git push` and `git pull` exchange only the objects the other side lacks, and finding them is cheap because objects are named by contents: "I have `2bedc86`; do you?" If the other side has a commit, it has that commit's entire history, by the hash chain of Part II.

## Where this is the working tool

- **Almost all software.** In the 2022 Stack Overflow survey, 93.9 % of 71,379 developers used git (96.7 % of professionals), and every project in [[Anatomy of a Tech Stack]] reaches its servers through it: a push triggers the automatic build and test run of [[Program Development Life Cycle and Testing]], and only a commit that passes is deployed. When a deployment breaks, the fix is often to redeploy the previous commit, which exists, complete, because commits are snapshots.
- **The Linux kernel.** Git was written for it. Its history holds about 1.5 million commits, and a single release, 7.2 in August 2026, took changes from 2,652 developers: the working proof that content-named snapshots scale.
- **Finding the commit that broke something.** `git bisect` is in daily use on large projects, where a regression appears among hundreds of commits merged in a week; [[Searching]] carries the halving argument.
- **Beyond code.** Anything stored as text can live in git: much of the world's documentation, server configuration and, increasingly, scientific analysis, where a commit ID next to a published figure says exactly which code produced it.

## A short history

Version control is older than the personal computer. **SCCS**, written by Marc Rochkind at Bell Labs in 1972, kept the history of each file separately. **RCS** (Walter Tichy, 1982) stored each file's newest version whole and older ones as differences, because disks were small. **CVS** (Dick Grune, 1986) grouped files into projects on a central server that many people could use at once, and **Subversion** (version 1.0 in 2004) fixed many of its faults while keeping the central server. From about 2002 the Linux kernel used **BitKeeper**, a commercial distributed system whose owner let open-source developers use it free. In April 2005 the free version was withdrawn, after Andrew Tridgell worked out how to talk to its servers; his "reverse engineering", he later showed, began by connecting to one and typing `help`. Linus Torvalds, the kernel's creator, started a replacement around 3 April. On 7 April it made its own first commit, *Initial revision of "git", the information manager from hell*, and on 20 April the kernel's 2.6.12-rc3 release was made with it. In a 2007 talk he gave its rules, the ones measured above: a system that is not distributed, or that performs badly, is "not worth using", and disk or memory corruption must be noticed.

## Hands-on — run it yourself

Make a scratch folder, not inside another repository, and type:

```bash
git init -b main
echo "# Pendulum lab" > report.md
git add report.md
git commit -m "First draft"
git switch -c partner
echo "Result: T = 1.27 s at 40 cm." >> report.md
git commit -am "Add the result"
git switch main
cat report.md                      # the result line is not here: main never saw it
git merge partner                  # "Fast-forward": main had nothing new, so its label just moves up
git log --oneline --graph
cat .git/refs/heads/partner        # a branch, in full: one hash
git cat-file -p HEAD               # the commit object itself
```

Then run the lab, `python3 version-control-lab.py`. It builds every repository in a temporary folder, checks itself against the git on your machine, and writes `version-control-results.json`: the object store (A), the storage measurement (B), the hash chain (C), the three-way merge against `git merge-file` (D), bisect at five sizes (E) and the size of a branch (F). Try changing part B to edit two files per commit and predict the new object count before running it.

## Worked examples

### Example 1: naming an object

*What is the git ID of a file containing `hello` and a newline?*

*Trigger:* the question asks for a name, and in git a name is a hash of the contents. *Tool:* the object ID rule, SHA-1 of `"blob <length>\0"` followed by the bytes.

1. The contents are `h e l l o \n`: 6 bytes.
2. The header is `blob 6` followed by a zero byte.
3. Hash `b"blob 6\0hello\n"` with SHA-1: $\boxed{\texttt{ce013625030ba8dba906f756967f9e9ca394464a}}$. The file's name appears nowhere in the calculation, which is why renaming a file creates no new blob.

### Example 2: how much does a snapshot cost?

*A project has 50 files. The first commit stores all of them; each of the next 99 commits edits exactly one file. How many objects does git store?*

*Trigger:* "how much is stored" in a content-named store means "how many distinct contents". *Tool:* same bytes, same name, stored once.

1. Blobs: 50 first versions, plus one new version per later commit: $50 + 99 = 149$.
2. Trees: every commit has a different set of file IDs, so a different root tree: 100.
3. Commits: 100.
4. Total $149 + 100 + 100 = \boxed{349}$, against 5000 file copies in a folder of `final` files. The lab counted 349 objects on disk.

### Example 3: predict the merge

*Base: lines A, B, C. Ours changes B to B′. Theirs changes C to C″ and leaves B alone. What does the merge give? What if theirs had changed B to B″ instead?*

*Trigger:* two edits that started from a common commit. *Tool:* the three-way table, each side compared with the base.

1. Line A: unchanged on both sides, so A.
2. Line B: ours changed it, theirs did not, so take ours: B′.
3. Line C: theirs changed it, ours did not, so take theirs: C″.
4. Result: A, B′, C″, merged cleanly.
5. In the second case, B was changed on both sides to different things: **a conflict**, with B′ and B″ written between markers for a person to decide.

(Changes on *adjacent* lines also conflict in git, because no unchanged line separates the two edits into different chunks; that is the `while` loop's rule at work.)

### Example 4: bisect on a big history

*A bug appeared somewhere in 5000 commits. Each test takes 3 minutes (build and run). How long does `git bisect` need, and how long could testing one by one take?*

*Trigger:* a yes/no question about history that flips once, from good to bad. *Tool:* binary search halves the candidates per test, so about $\lceil \log_2 n \rceil$ tests.

1. The newest commit is known bad and the oldest known good, which leaves 4999 candidates for the first bad commit.
2. Tests: $\lceil \log_2 4999 \rceil = 13$, since $2^{12} = 4096 < 4999 \le 8192 = 2^{13}$.
3. Time: $13 \times 3 = 39$ minutes.
4. One at a time, the worst case is 4998 tests: $4998 \times 3$ minutes $\approx$ **10.4 days**.

### Example 5: find the merge base

*`main` is at G, with history G → E → C → A. `partner` is at F, with history F → D → C → A. Where is the merge base, and what is compared?*

*Trigger:* two branch tips about to be merged. *Tool:* graph reachability: the ancestors of each tip, intersected.

1. Ancestors of G: {G, E, C, A}. Ancestors of F: {F, D, C, A}.
2. Shared: {C, A}. A is an ancestor of C, so C is later: **the merge base is C**.
3. Git compares C with G (what `main` did) and C with F (what `partner` did), and the merge commit gets two parents, G and F.

A is a common ancestor too, but it is the wrong base. Suppose C changed a line from x to y, and `main` later changed it to z while `partner` left it at y. Against C, only `main` changed the line, so the merge takes z. Against A, both sides differ from x, in different ways, and git would report a conflict that never happened.

## Common Misconceptions (Teaching Notes)

### 1. "Git stores the changes"

Students picture a list of edits, replayed to rebuild the file. Git's model is snapshots: each commit names a complete tree, and differences are computed when asked for.

**Fix:** run `git cat-file -p HEAD^{tree}` and show that it lists every file, changed or not. Then admit the half-truth honestly: when git packs objects for storage, it saves space by storing near-identical objects as differences (the lab: 153 kB of objects became 27 kB). That is compression underneath; the model a user works with is the snapshot.

### 2. "A branch is a copy of the project"

The folder-of-copies habit says a branch must duplicate the files.

**Fix:** `cat .git/refs/heads/partner`. One hash, 41 bytes. Creating a branch copies nothing; it adds a label.

### 3. "I committed, so it's on GitHub"

**Fix:** a commit is written into your own `.git/` and nowhere else; `git push` is the separate step that sends it. Commit freely and often; push when the work should be shared. A laptop that dies with unpushed commits loses them.

### 4. "Git and GitHub are the same thing"

**Fix:** git is the program and the storage format, and runs with no network at all. GitHub (like GitLab, Gitee or a school server) is a company hosting one more clone, with web pages, review tools and automation around it.

### 5. "A merge conflict means someone made a mistake"

**Fix:** a conflict means two people changed the same lines differently, and git refuses to guess which matters more. That is the tool working. Read both versions, often keep parts of both, and commit the result.

### 6. "I deleted the commit, so the leaked password is gone"

A student commits an API key, notices, and rewrites the history to remove it.

**Fix:** if the commit was ever pushed, the key has been copied to the server and to anyone who pulled, and public repositories are scanned for keys within minutes. Rewriting history changes IDs on your copy only (Part II). The only fix is to **revoke the key and issue a new one**; then keep keys out of source code altogether ([[Encryption]] on API keys).

## Exam Notes

### Where this is *not* examined

Version control is **not examined** on any board on file. A `pdftotext` sweep of Cambridge 0478 (2026–28), Cambridge 9618 (2027–29), the IB Computer Science guide (first assessment 2027) and the AP Computer Science A course description finds no mention of version control, git, repositories or commits as assessed content. The IB guide's only nearby wording is in its framing, not its syllabus: under international-mindedness it names "development platforms and knowledge repositories" as arenas for global collaboration, and its approaches to learning ask students to work in teams. AP Computer Science Principles was not checked, since its course description is not on file.

What the exams do examine, and where those tools live:

| Examined topic | Board and section | Card |
|---|---|---|
| maintenance: corrective, adaptive, perfective | 9618 §12.3 | [[Program Development Life Cycle and Testing]] |
| binary search and its $\log_2 n$ cost | 9618 §19.1a; IB B2.4 | [[Searching]] |
| hashing to a record's address | 9618 §13.2; IB B4.1 | [[Hash Tables]] |
| graphs as a data structure | 9618 §18.1, §19.1c | [[Graphs]] |
| hash chains and tamper evidence | 0478 §5.2; IB A2.1 | [[Digital Currency and Blockchain]] |

For the IB internal assessment and any coursework, a commit history is the honest record of how a solution was developed, which is what a development log is for.

## Connections

- **Parent:** [[Anatomy of a Tech Stack]] — the system that code is pushed to; version control is how it gets there.
- **Built on:** [[Hash Tables]] — naming by a hash of the contents; [[Graphs]] — the commit history is a directed acyclic graph, and the merge base is a reachability question; [[Searching]] — `git bisect` is binary search on time.
- **Same idea, other job:** [[Digital Currency and Blockchain]] — a hash chain that makes any change to the past visible.
- **Process:** [[Program Development Life Cycle and Testing]] — every commit can trigger the full test plan, and maintenance happens on branches.
- **Caution:** [[Encryption]] — why a key committed once must be revoked, not deleted.

## Sources

- Git documentation, *Pro Git* (Chacon and Straub), §10.2 "Git Objects" and §10.3 "Git References": the object format and branch files used in part A of the lab. https://git-scm.com/book/en/v2/Git-Internals-Git-Objects
- Git reference manual: `git-merge-file`, `git-bisect`, `git-merge-base`, `git-fast-import`. https://git-scm.com/docs
- M. J. Rochkind, "The Source Code Control System", *IEEE Transactions on Software Engineering* SE-1(4), 364–370, 1975.
- W. F. Tichy, "RCS — A System for Version Control", *Software: Practice and Experience* 15(7), 637–654, 1985 (first presented at ICSE 1982).
- E. W. Myers, "An O(ND) Difference Algorithm and Its Variations", *Algorithmica* 1, 251–266, 1986: git's default diff.
- LWN.net, "Tridgell: BitKeeper and the 'reverse engineering'", 21 April 2005 (https://lwn.net/Articles/132938/); git's own repository, first commit `e83c516`, 7 April 2005; Linux v2.6.12-rc3 release message, 20 April 2005.
- L. Torvalds, talk on git at Google, 3 May 2007 (transcript).
- Stack Overflow Developer Survey 2022, version control section (https://survey.stackoverflow.co/2022/); LWN.net kernel development statistics for 7.2 (https://lwn.net/Articles/1088776/).
- Git release notes 2.13.0 (2017, collision detection), 2.29.0 (2020, SHA-256), 2.34.0 (2021, `ort` the default merge strategy).
- S. Khanna, K. Kunal and B. C. Pierce, "A Formal Investigation of Diff3", FSTTCS 2007: the algorithm behind `merge3`.
- M. Stevens, E. Bursztein, P. Karpman, A. Albertini and Y. Markov, "The first collision for full SHA-1", CRYPTO 2017. https://shattered.io
- All measurements: `version-control-lab.py` and `version-control-results.json`, in the same folder, run with git 2.54.

## LaTeX Reference

| Symbol | LaTeX | Notes |
|--------|-------|-------|
| $\log_2 n$ | `\log_2 n` | halvings from $n$ candidates to one: the bisect test count |
| $\lceil x \rceil$ | `\lceil x \rceil` | round up: a fraction of a test is still a test |
| $\texttt{ce01362}$ | `\texttt{ce01362}` | a hash, set in typewriter type |
| $\boxed{x}$ | `\boxed{x}` | final answer |

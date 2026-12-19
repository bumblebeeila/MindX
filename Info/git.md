
# Git Reference

## 1. General Syntax

`git <command> [options] [arguments]`

| Symbol | Meaning |
| --- | --- |
| `<>` | Required argument |
| `[]` | Optional argument |
| `.` | Current directory |
| `..` | Parent directory (in filesystem paths) |
| `~` | Home directory (shell-dependent) |
| `*` | Wildcard |
| `--` | Separates options/revisions from file paths |
| `HEAD` | Current commit |
| `HEAD~1` | First parent of the current commit |
| `HEAD~n` | Follow the first parent n times |

## 2. Help

| Command | Description |
| --- | --- |
| `git --version` | Show installed Git version |
| `git help` | List common commands |
| `git help -a` | List available commands |
| `git help -g` | List Git guides |
| `git help <command>` | Open full documentation |
| `git <command> -h` | Show short usage and options |

## 3. Configuration

Configuration priority (lowest to highest):

`--system → --global → --local`

### `git config`

| Option | Description |
| --- | --- |
| `--system` | System-wide configuration |
| `--global` | Current user's configuration |
| `--local` | Current repository's configuration |
| `--list`, `-l` | List settings |
| `--show-origin` | Show configuration file sources |
| `--show-scope` | Show configuration scopes |
| `--get` | Retrieve a value |
| `--get-all` | Retrieve all values of a key |
| `--add` | Append a value |
| `--unset` | Remove a single value |
| `--unset-all` | Remove all values of a key |
| `--edit`, `-e` | Open configuration in editor |

### Examples

```powershell
git config --global --list
git config --list --show-origin --show-scope

git config --global user.name
git config --global user.name "<name>"
git config --global user.email "<email>"

git config --global init.defaultBranch main
git config --global core.editor "code --wait"

git config --global --add safe.directory D:/MindX
git config --get core.autocrlf
git config --global core.autocrlf input

git config --global --edit
```

### Configuration files

| Scope | File |
| --- | --- |
| System | Installation-dependent |
| Global | `$HOME/.gitconfig` (usually) |
| Local | `.git/config` |

### Common configuration keys

| Key | Purpose |
| --- | --- |
| `user.name` | Commit author name |
| `user.email` | Commit author email |
| `core.editor` | Default text editor |
| `core.autocrlf` | Automatic line-ending conversion |
| `init.defaultBranch` | Default initial branch name |
| `safe.directory` | Trusted repository directory |
| `alias.<name>` | Custom Git command alias |

### Line endings

| Value of `core.autocrlf` | Behavior |
| --- | --- |
| `true` | Normalize to LF, checkout as CRLF |
| `input` | Normalize to LF, no checkout conversion |
| `false` | Disable conversion via this setting |

- LF: `\n`
- CRLF: `\r\n`

## 4. Repository Initialization

### `git init`

Initialize a repository.

| Option | Description |
| --- | --- |
| `<directory>` | Initialize specified directory |
| `-b <name>` | Set initial branch name |
| `--initial-branch=<name>` | Same as `-b` |
| `--quiet`, `-q` | Suppress normal output |
| `--bare` | Create repository without working tree |

```powershell
git init
git init -b main
git init MyProject
git rev-parse --show-toplevel
```

`.git/` contains repository history, metadata, configuration
and references.

## 5. Git Areas

```text
Working directory
       |
       | git add
       v
Staging area (index)
       |
       | git commit
       v
Repository (HEAD)
```

- Working directory: actual project files.
- Staging area: snapshot prepared for the next commit.
- Repository: recorded commit history.

## 6. Status

### `git status`

Show working directory and staging area status.

| Option | Description |
| --- | --- |
| `-s`, `--short` | Compact output |
| `-b`, `--branch` | Include branch information |
| `-uall` | Show individual untracked files |
| `-uno` | Hide untracked files |
| `--ignored` | Include ignored files |

```powershell
git status
git status -sb
git status --ignored
```

### Short status symbols

| Symbol | Meaning |
| --- | --- |
| `??` | Untracked |
| `!!` | Ignored |
| `A` | Added |
| `M` | Modified |
| `D` | Deleted |
| `R` | Renamed |
| `C` | Copied |
| `U` | Unmerged |

The first column represents the index.
The second column represents the working directory.

## 7. Staging

### `git add`

Add changes to the staging area.

| Option | Description |
| --- | --- |
| `<file>` | Stage specified file |
| `.` | Stage changes under current directory |
| `-A`, `--all` | Stage all repository changes |
| `-u`, `--update` | Stage tracked modifications/deletions |
| `-p`, `--patch` | Interactively stage individual changes |
| `-i`, `--interactive` | Interactive staging menu |
| `-f`, `--force` | Include ignored files |
| `-n`, `--dry-run` | Preview without staging |

```powershell
git add .
git add BT1.py
git add -A
git add -p
git add -n .
```

Saving a file after staging it does not update the staged
snapshot automatically. Run `git add` again.

## 8. Removing and Renaming

### `git rm`

Remove files from the index and, by default, disk.

| Option | Description |
| --- | --- |
| `-r` | Recursively remove directories |
| `--cached` | Remove from index only |
| `-f`, `--force` | Override safety checks |
| `-n`, `--dry-run` | Preview removal |

```powershell
git rm file.py
git rm --cached file.py
git rm -r --cached .vscode/
git rm -r --cached .
```

Rebuild index after changing `.gitignore`:

```powershell
git rm -r --cached .
git add .
git status
```

### `git mv`

Move or rename a file and stage the change.

```powershell
git mv old.py new.py
```

Equivalent to moving the file manually and staging
the resulting changes.

## 9. Commits

### `git commit`

Create a commit from the staged snapshot.

| Option | Description |
| --- | --- |
| `-m <message>` | Specify commit message |
| `-a`, `--all` | Automatically stage tracked changes |
| `-am <message>` | Combine `-a` and `-m` |
| `--amend` | Replace the latest commit |
| `--no-edit` | Keep the existing commit message when amending |
| `--allow-empty` | Allow a commit without file changes |
| `--dry-run` | Preview commit contents |
| `-v`, `--verbose` | Show diff in commit message editor |

```powershell
git commit -m "Initial commit"
git commit -am "Update application"
git commit --amend
git commit --amend --no-edit
git commit --amend -m "Corrected message"
```

- `-a` does not include new, untracked files.
- Commits are immutable.
- Amending creates a replacement commit with a new hash.
- Avoid amending commits already shared with others.

## 10. History

### `git log`

Display commit history.

| Option | Description |
| --- | --- |
| `--oneline` | One line per commit |
| `--graph` | Draw commit graph |
| `--all` | Include all refs |
| `--decorate` | Display branch/tag names |
| `-n <number>` | Limit commit count |
| `-p`, `--patch` | Show changes in each commit |
| `--stat` | Show file change statistics |
| `--name-only` | Show changed file names |
| `--name-status` | Show changed file names and status |
| `--reverse` | Reverse output order |
| `--author=<name>` | Filter by author |
| `--grep=<pattern>` | Filter by commit message |
| `--since=<date>` | Filter by start date |
| `--until=<date>` | Filter by end date |

```powershell
git log --oneline
git log --graph --oneline --all --decorate
git log -n 5
git log -p
git log --stat
git log -- BT1.py
```

### `git show`

Inspect a commit or Git object.

```powershell
git show HEAD
git show HEAD~1
git show <hash>
git show --stat <hash>
git show <hash>:BT1.py
```

### `git reflog`

Show local reference history, including commits that
became unreachable after amend or reset.

```powershell
git reflog
git reflog -n 10
```

## 11. Comparing Changes

### `git diff`

| Option | Description |
| --- | --- |
| No options | Working directory vs. index |
| `--cached`, `--staged` | Index vs. HEAD |
| `HEAD` | Working directory vs. HEAD |
| `--stat` | Change statistics |
| `--name-only` | Changed file names |
| `--name-status` | Changed file names and status |
| `--word-diff` | Word-level differences |
| `-w` | Ignore whitespace differences |
| `-U<n>` | Number of context lines |
| `--check` | Check whitespace errors |

```powershell
git diff
git diff --cached
git diff HEAD
git diff --cached --stat
git diff -- BT1.py
git diff <commit1> <commit2>
```

Untracked files are not included in ordinary diffs.

## 12. Branches

### `git branch`

Manage branches.

| Option | Description |
| --- | --- |
| No options | List local branches |
| `<name>` | Create branch |
| `-a`, `--all` | List local and remote-tracking branches |
| `-r`, `--remotes` | List remote-tracking branches |
| `-v` | Show latest commit of each branch |
| `-vv` | Include upstream information |
| `-m` | Rename branch |
| `-M` | Force rename |
| `-d` | Safely delete branch |
| `-D` | Force delete branch |
| `--merged` | List merged branches |
| `--no-merged` | List unmerged branches |

```powershell
git branch
git branch -m main
git branch experiment
git branch -d experiment
```

### `git switch`

Switch between branches.

| Option | Description |
| --- | --- |
| `<branch>` | Switch to branch |
| `-c <name>` | Create and switch |
| `-C <name>` | Create/reset and switch |
| `-` | Switch to previous branch |
| `--detach` | Switch directly to a commit |

```powershell
git switch main
git switch -c experiment
git switch -
```

### `git merge`

Merge another branch into the current branch.

| Option | Description |
| --- | --- |
| `<branch>` | Branch to merge |
| `--ff-only` | Allow only fast-forward merge |
| `--no-ff` | Create merge commit when merging |
| `--no-commit` | Stop before creating merge commit |
| `--squash` | Stage combined changes without merge history |
| `--abort` | Abort an ongoing merge |

```powershell
git switch main
git merge experiment
git merge --abort
```

## 13. Undoing Changes

### `git restore`

Restore working directory or index contents.

| Option | Description |
| --- | --- |
| `<file>` | Restore file from index |
| `--staged`, `-S` | Restore index from HEAD |
| `--worktree`, `-W` | Restore working directory |
| `--source=<commit>` | Restore from specified commit |
| `-p`, `--patch` | Interactively restore changes |

```powershell
git restore BT1.py
git restore --staged BT1.py
git restore --staged .
git restore --source=HEAD~1 BT1.py
```

WARNING: Restoring working directory files may discard
uncommitted changes.

### `git reset`

Move the current branch pointer to another commit.

| Mode | HEAD | Index | Working directory |
| --- | --- | --- | --- |
| `--soft` | Reset | Keep | Keep |
| `--mixed` | Reset | Reset | Keep |
| `--hard` | Reset | Reset | Reset |

Default mode: `--mixed`.

```powershell
git reset --soft HEAD~1
git reset --mixed HEAD~1
git reset --hard HEAD~1
```

WARNING: `--hard` can destroy uncommitted changes.

### `git revert`

Create a new commit that reverses another commit.

```powershell
git revert <hash>
git revert HEAD
git revert --no-edit HEAD
```

Prefer revert over reset when undoing shared commits.

## 14. Temporary Changes

### `git stash`

Temporarily save uncommitted changes.

| Command/option | Description |
| --- | --- |
| `push` | Save changes |
| `-m <message>` | Name stash |
| `-u` | Include untracked files |
| `-a` | Include untracked and ignored files |
| `list` | List stashes |
| `show` | Inspect stash |
| `apply` | Restore stash without removing it |
| `pop` | Restore and remove stash on success |
| `drop` | Delete specified stash |
| `clear` | Delete all stashes |

```powershell
git stash push -u -m "Unfinished application"
git stash list
git stash show -p
git stash pop
```

## 15. Remote Repositories

### `git remote`

```powershell
git remote -v
git remote add origin <url>
git remote remove origin
git remote set-url origin <url>
```

### `git clone`

```powershell
git clone <url>
git clone <url> <directory>
git clone -b <branch> <url>
git clone --depth 1 <url>
```

### `git push`

| Option | Description |
| --- | --- |
| `-u`, `--set-upstream` | Set upstream tracking branch |
| `--all` | Push all local branches |
| `--tags` | Push tags |
| `--force` | Force overwrite remote history |
| `--force-with-lease` | Force push with additional safety check |
| `--delete` | Delete remote branch |

```powershell
git push -u origin main
git push
```

### `git fetch` / `git pull`

- Fetch: download remote changes without integrating them.
- Pull: fetch and integrate remote changes.

```powershell
git fetch
git fetch --all
git fetch --prune

git pull
git pull --rebase
git pull --ff-only
```

## 16. Ignoring Files

### `.gitignore`

Place in repository root or relevant subdirectory.

| Pattern | Meaning |
| --- | --- |
| `# comment` | Comment |
| `*.exe` | Ignore matching extension |
| `build/` | Ignore directories named build |
| `/build/` | Ignore build relative to this .gitignore |
| `!file.txt` | Negate a previous ignore pattern |
| `**/temp/` | Match temp directories at any depth |

Ignored files already tracked remain tracked.

### Python / Qt Designer template

```gitignore
# Python
__pycache__/
*.py[cod]

# Virtual environments
.venv/
venv/
env/

# Editor
.vscode/

# Build
build/
dist/
*.egg-info/

# Temporary files
*.log
*.tmp

# Secrets
.env

# Windows
Thumbs.db
Desktop.ini
```

Keep Python source files and Qt Designer `.ui` files.

### Inspect ignored files

```powershell
git check-ignore -v <file>
git status --ignored
git ls-files
```

## 17. Git Aliases

Create shortcuts for frequently used commands.

```powershell
git config --global alias.st status
git config --global alias.co switch
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.lg "log --graph --oneline --all --decorate"
```

Usage:

```powershell
git st
git lg
git ci -m "Update application"
```

## 18. PowerShell Utilities

These are PowerShell/VS Code commands, not Git commands.

```powershell
# List hidden repository contents
Get-ChildItem .git -Force

# Read configuration
Get-Content ~/.gitconfig

# Edit global configuration
code "$HOME/.gitconfig"

# Edit repository ignore rules
code .gitignore

# Move misplaced .gitignore
Move-Item -LiteralPath './~/.gitignore' -Destination './.gitignore'

# Show current directory
Get-Location
```

When passing paths to external applications, use `$HOME`
instead of `~` to avoid incorrect path expansion.

## 19. Daily Workflow

```powershell
git status
git diff
git add .
git diff --cached
git commit -m "Describe changes"
git log --oneline
```

## 20. TODO

- [ ] Fix Windows folder ownership for D:/MindX.
- [ ] Connect local repository to GitHub.
- [ ] Practice branching and merging.
- [ ] Practice restoring commits and files.
- [ ] Learn interactive rebase.
- [ ] Learn automated testing and CI/CD.

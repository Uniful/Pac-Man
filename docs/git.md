make run
OR
uv run python pac-man.py config.json
OR
source .venv/bin/activate
python pac-man.py config.json

% git remote     
origin

 % git remote -v  # -v for verbose, gives more info than just git remote
origin	git@github.com:Uniful/Pac-Man.git (fetch)
origin	git@github.com:Uniful/Pac-Man.git (push)


branches
main
 │
 ├── jana
 │
 └── mickael
 
% git branch
  jana
* main
  mickael
  feature/1-loader

git branch          # Lists local branches
git branch -r       # Lists remote-tracking branches
git branch -a       # lists all branches (local and remote)
	
# Creates a local branch tracking a remote branch
git switch --track origin/new_branch_name

git fetch origin	        # Updates remote-tracking branches
git fetch --prune origin  # the above plus removes references to
                            deleted remote branches
	
Deletes a local branch if Git considers that it is safely merged
git branch -d new_branch_name

Delete a remote branch on GitHub:
git push origin --delete branch-name

----------------------------------------------------------------


── Create each new feature branch from main, because main should contain 
the latest stable version of your Pac-Man project.
On GitHub
1. Open the issue you created.
2. In the right sidebar, find Development → Create a branch.
3. Enter a name, for example feature/4-maze.
4. Under Branch source, select main.
5. Click Create branch.
── Then, on your campus computer
Since the branch was created on GitHub, you need to fetch it:
git fetch origin
git switch --track origin/feature/4-maze
── When the feature is finished
git add .
git commit -m "Implement maze generation (#4)"
git push
── Then create a Pull Request on GitHub:
- Base: main
- Compare: feature/4-maze
- Description: Closes #4
- move it to InReview
── After your partner reviews it, merge it into main.


connection between local mickael branch and origin/mickael is established with:
% git branch -u origin/mickael mickael
then just use "$git push" instead of "$git push origin mickael",

When either of you finishes a feature:
1. Push changes to your personal branch.
2. Open GitHub → Pull requests → New pull request.
3. Select main as the base branch and jana or partner as the compare branch.
4. Review the changes together.
5. Merge into main.
After merging, both of you should update your working branches with the latest changes from main.

For example, on your Mac mini:
git switch main
git pull origin main

git switch jana
git merge main           # merges main into jana
git push                 # push updated jana

Your partner does the equivalent on their branch.

Compares the current committed contents of both branches:
git diff main jana
Green (+) — lines added or modified in jana.
Red (-) — lines removed or replaced compared with main.

Shows changes introduced on jana since its common ancestor 
with main. This is particularly useful when preparing 
a pull request:
git diff main...jana

git diff --name-status main jana
git diff --stat main jana

To see commits in jana that aren't in main:
git log main..jana --oneline

To see commits in main that aren't in jana:
git log jana..main --oneline

Compare on GitHub
You can also compare branches visually:
1. Open your Pac-Man repository on GitHub.
2. Select Pull requests → New pull request.
3. Set base: main and compare: jana.
4. GitHub displays the commits and changed files.
You don't need to create the pull request to see the differences.

----------------------------------------------------------------

COMPARE YOUR LOCAL FILES WITH THE LATEST VERSION ON GITHUG
without modifying your working files,
before pulling anything:
git fetch origin
git diff --stat origin/main origin/jana

- See new commits:
git log HEAD..origin/jana --oneline

- See which files changed:
git diff --stat HEAD origin/jana

- see differences local vs remote code:
git diff HEAD origin/jana

In the diff:
- + green lines were added.
- - red lines were removed.

- Update your local branch
Once you've reviewed the changes:
git pull --ff-only                # ff = fast-forward
This updates your local branch with the latest commits from GitHub,
provided a fast-forward is possible.
If Git reports that your branches have diverged, 
don't force the pull; we can examine the differences first.

-------------------------------------------------------------------

For your everyday workflow between campus and home, I recommend:

git pull --ff-only              # Start working
git add, git commit, git push   # Finish working 

-------------------------------------------------------------------
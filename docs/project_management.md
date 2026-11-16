Issue	Task	Assigned to
#2	Project setup and dependencies	Jana
#1	JSON configuration loader	    Mickael
#3	Configuration validation	    Mickael
#4	Maze generator integration	    Jana
#5	Graphical window and renderer	      jana
#6	Main menu	                    To decide
#7	Player movement	                jana
#8	Ghost movement and AI	        mike
#9	Pacgums and scoring	          jana
#10	Highscore system	            To decide
#11	Game progression and levels	    To decide
#12	Cheat mode	                    To decide
#13	Testing	                        Together
#14	Packaging and deployment	    To decide
#15	README and documentation	    Together

pdf evaluation

GitHub Issues are essentially tasks, but
they can also represent bugs, feature requests, 
or questions that need to be resolved

KanBan Board:
Backlog column      # all the possible known tasks
ToDo                # those who needs to be done
In Progress
InReview
Done

Very common professional development workflow
GITHUB ISSUE #1
       Implement JSON loader
               │
               ▼
        KANBAN BOARD
          In Progress
               │
               ▼
         GIT BRANCH
   feature/1-config-loader
               │
               ▼
          WRITE CODE
         src/config.py
               │
               ▼
           COMMIT
   "Implement loader (#1)"   # use the number in the comment (#1) 
               │             # #1 creates a reference to Issue #1 
               ▼                                        in Github
         PULL REQUEST        # in github: Compare & pull request
          Closes #1          # In its description, write: Closes #1
               │             # Closes #1 is special GitHub keyword
               ▼             # Issue #4 remains open
          CODE REVIEW        # partner reviews your code
               │
               ▼
         MERGE TO MAIN       # When the pull request is merged into the 
               │             # repository's default branch, GitHub 
               ▼             # automatically closes Issue #1
      ISSUE #1 CLOSED
               │
               ▼
        KANBAN → DONE



INSTRUCTIONS FOR WORKFLOW:

To attach branch to your github main:
git fetch origin
git switch --track origin/feature/1-loader
or
git fetch origin
git checkout feature/1-loader

Work on feature/1-loader branch
While working keep add/commint/push:
git add src/loader.py
git commit -m "Implement JSON loader (#1)" !!! include (#1) in the comment, it references the issue
git push -u origin feature/1-loader

When finished working on the feature:
Compare & pull request
In its description, write: Closes #1 - Closes #1 is special GitHub keyword
Issue #1 remains open
partner reviews your code
request Uniful as a reviewer on GitHub.
She can examine the changes, leave comments, request modifications or approve.
You make corrections if necessary
If Uniful requests changes, you modify the code on the same feature branch and push again. The Pull Request updates automatically.

After approval, one of us clicks Merge pull request.
Issue #4 closes automatically
Delete the feature branch
The completed code remains in main. You can safely delete the merged branch.

Who should merge the Pull Request?
GitHub allows anyone with sufficient repository permissions to merge, unless branch protection rules restrict it.
For your two-person project, I suggest this agreement:
Action                      Responsible
Write the code              Author
Create the Pull Request	    Author
Review the code	            Other developer
Make requested corrections	Author
Approve the Pull Request	Reviewer
Merge into main	            Author, after approval
Is it possible that someone merge without review?
Yes, by default GitHub may allow it. Merely requesting a review does not necessarily prevent merging.
If you want to enforce your agreement technically, GitHub has branch protection rules that can require an approving review before merging into main. Availability and enforcement depend on the repository's visibility and GitHub plan.
For now, you can simply agree that neither of you merges without the other's review.

------------------------------------------------------------------

Typical branch prefixes - according to the type of issue:
Prefix	Purpose	                              Example
feature/    New functionality	                        eature/4-maze
fix/	      Bug correction	                        fix/12-collision
chore/	Project setup, dependencies, maintenance  chore/2-project-setup
docs/	      Documentation	                        docs/8-architecture
test/	      Adding or improving tests	            test/15-maze
refactor/	Improving code without changing behavior  refactor/10-game-loop

------------------------------------------------------------------

MANAGEMENT KANBAN

What are Kanban, Gantt, Scrum and Agile?
These terms are commonly used in professional software development, but they describe different things.
Kanban — visual task management
Kanban is a method of organizing work using a board with columns representing different stages.

For example, your Pac-Man project could have:
📋 To Do	      🔨 In Progress	👀 Review	      ✅ Done
JSON config       Maze integration	Project setup     GitHub repository
Player movement	Graphical window		
Ghost AI			
Highscores			
Game packaging			

Each task is represented by a card that moves from left to right.

For example:
Task: Implement maze generation

Initially: To Do
When you start: In Progress

When you finish and ask your partner to review: Review
After testing and merging: Done

Why Kanban is useful
You can immediately see:
- What needs to be done.
- Who is working on what.
- Which tasks are blocked.
- What is ready for review.
- What has been completed.
Kanban is widely used in professional software development, particularly for teams that continuously deliver features.

For two students working on Pac-Man, I think Kanban is ideal.
Gantt chart — project timeline
A Gantt chart represents tasks over time.

For example, suppose you plan to finish Pac-Man in six weeks.
Task	                    W1	W2	W3	W4	W5	W6
Setup and architecture	    █					
Configuration and maze	        █	█				
Player and graphics		        █	█			
Ghost AI			                █	█		
Game progression				        █	█	
Testing and packaging					    █	█


This helps you answer:

Are we progressing according to our original plan?

For example, if ghost AI was supposed to finish in week 4 but takes until week 5, you can document the delay and explain how you adjusted your schedule.

Gantt charts are particularly common in projects with fixed deadlines, dependencies and multiple teams.

For your project, a simple timeline is sufficient.

------------------------------------------------------------------
OTHER MANAGEMNENT METHODS (SCRUM AND AGILE)

SCRUM
Scrum — iterative development
Scrum is an Agile framework that organizes development into fixed periods called sprints, often one or two weeks.
At the beginning of each sprint, the team decides what it wants to accomplish.
At the end, the team reviews the results.
For example:
Sprint 1 — Project foundation
- Set up GitHub.
- Implement configuration.
- Generate a maze.
- Display a graphical window.
Sprint 2 — Playable prototype
- Player movement.
- Wall collisions.
- Pacgums.
- Basic scoring.
Sprint 3 — Ghosts
- Autonomous movement.
- Chasing.
- Collisions.
- Power pellets.
Scrum also defines specific roles and meetings. For a two-person student project, full Scrum would probably be unnecessarily complicated.
However, working in short iterations is a very good idea.

AGILE
Agile — the broader philosophy
Agile isn't a specific tool.

It's an approach to software development emphasizing:
- Working software over excessive documentation.
- Collaboration.
- Frequent feedback.
- Adapting to changes.
- Delivering functionality incrementally.
Both Scrum and Kanban can support Agile development.

In professional environments, you'll encounter teams using Scrum, Kanban, or a combination of both.

What do professional developers actually use?
Many software teams use tools such as:
Tool	                  Common use
GitHub Projects	      Issues, Kanban boards, Git integration
Jira,	Scrum, Kanban     sprint planning, issue tracking
Trello	            Simple Kanban boards
Notion	            Documentation, tasks, team knowledge
GitLab	            Code hosting, issues, CI/CD and project management
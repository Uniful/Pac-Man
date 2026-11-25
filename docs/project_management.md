# Project Management

**Project:** Pac-Man — Ghosts! More Ghosts!  
**Team:** mbouyer and jaockova  
**Period:** November 2026

## 1. Management Approach

The project was developed by a team of two using **GitHub Projects, GitHub Issues, Git branches, and Pull Requests**.

We chose a **Kanban-based approach** because it is simple, visual, and integrates directly with our GitHub repository.

This allowed us to organize tasks, divide responsibilities, track progress, and review each other's code before integrating changes.

We did not use a formal Scrum framework or fixed-length sprints. Instead, we worked incrementally, adjusting priorities as the project progressed.

## 2. Team Organization

Responsibilities were divided according to the main components of the game.

| Issue | Task | Assigned to |
|---|---|---|
| #2 | Project setup and dependencies | Jana |
| #1 | JSON configuration loader | Mickael |
| #3 | Configuration validation | Mickael |
| #4 | Maze generator integration | Jana |
| #5 | Graphical window and renderer | Jana |
| #6 | Main menu | Jana |
| #7 | Player movement | Jana |
| #8 | Ghost movement and AI | Mickael |
| #9 | Pacgums and scoring | Jana |
| #21 | Highscore system | Mickael |
| #11 | Game progression and levels | Mickael |
| #12 | Cheat mode | Mickael |
| #13 | Testing | Both |
| #14 | Packaging and deployment | Jana |
| #15 | README and documentation | Both |

Although tasks were assigned individually, integration, debugging, and discussions about implementation were shared between the team members.

## 3. Kanban Board

We used GitHub Projects to organize tasks into five columns:

| Column | Purpose |
|---|---|
| **Backlog** | Identified tasks that had not yet been scheduled |
| **To Do** | Tasks selected for implementation |
| **In Progress** | Tasks currently being developed |
| **In Review** | Completed implementations awaiting review |
| **Done** | Completed and integrated tasks |

Each issue represented a feature, technical task, bug fix, or documentation requirement.

Tasks moved through the board as work progressed.

The Kanban board helped us visualize the state of the project and identify tasks that still needed attention.

## 4. Development Workflow

We followed an issue-based Git workflow.

```text
         CREATE GITHUB ISSUE
                 |
                 v
          ADD TO KANBAN
                 |
                 v
         ASSIGN TEAM MEMBER
                 |
                 v
        MOVE TO IN PROGRESS
                 |
                 v
         CREATE GIT BRANCH
                 |
                 v
          IMPLEMENT FEATURE
                 |
                 v
           COMMIT & PUSH
                 |
                 v
         CREATE PULL REQUEST
                 |
                 v
           MOVE TO REVIEW
                 |
                 v
            CODE REVIEW
                 |
          +------+------+
          |             |
          v             v
    CHANGES NEEDED   APPROVED
          |             |
          v             |
      CORRECTIONS        |
          |             |
          +------+------+
                 |
                 v
           MERGE TO MAIN
                 |
                 v
            ISSUE CLOSED
                 |
                 v
             KANBAN DONE
```

### Example: Maze Generation

The maze generation feature was tracked through **Issue #4**.

A dedicated branch, `feature/4-maze`, was used to implement the maze integration.

Development included:
- Integrating the supplied A-Maze-ing package.
- Representing maze walls using bitmasks.
- Implementing movement validation.
- Testing movement boundaries and wall detection.

Once the implementation was ready, changes were submitted through a Pull Request for integration.

This workflow was also used for other project components.

## 5. Branch Naming Convention

We used descriptive branch names related to GitHub Issues.

| Prefix | Purpose | Example |
|---|---|---|
| `feature/` | New functionality | `feature/4-maze` |
| `fix/` | Bug corrections | `fix/12-collision` |
| `chore/` | Setup and maintenance | `chore/2-setup` |
| `docs/` | Documentation | `docs/architecture` |
| `test/` | Automated tests | `test/maze` |
| `refactor/` | Code improvements | `refactor/game-loop` |

The issue number could be included in the branch name to identify the related task.

This made it easier to follow development and connect source-code changes with the corresponding issues.

## 6. Pull Requests and Code Reviews

We used Pull Requests to integrate completed features into the main branch.

The intended workflow was:

1. The developer implemented a feature on a separate branch.
2. Changes were committed and pushed to GitHub.
3. The developer created a Pull Request.
4. The other team member reviewed the changes.
5. Any necessary corrections were made on the same branch.
6. The completed feature was merged into `main`.

When applicable, Pull Request descriptions included GitHub closing keywords such as:

```text
Closes #4
```

This allows GitHub to automatically close the corresponding issue when the Pull Request is merged into the default branch.

The Pull Request history provides evidence of implementation, review, and integration.

## 7. Collaboration and Integration

The team worked on separate components to reduce conflicts.

However, the components were interconnected. For example:

- Player movement depends on maze movement validation.
- Ghost behavior depends on maze pathfinding.
- The renderer depends on the game state.
- Game progression depends on configuration and scoring.
- Menu navigation interacts with gameplay and highscores.

As these components became available, they were integrated into the main application.

Git branches allowed us to work independently, while Pull Requests provided a controlled integration process.

## 8. Progress Tracking

GitHub Projects was used to monitor progress throughout development.

We tracked tasks from their initial creation to completion using the Kanban board.

The following GitHub elements provide evidence of progress:

- **Issues:** Task descriptions, assignments, and requirements.
- **Project board:** Task status and overall progress.
- **Branches:** Independent feature development.
- **Commits:** Implementation history.
- **Pull Requests:** Code integration and review.

Together, these records provide a history of how the project evolved.

## 9. Project Priorities

Our main priority was to implement the mandatory requirements of the subject.

Development focused on:

1. Project setup and configuration.
2. Maze generation and graphical rendering.
3. Player movement and pacgums.
4. Ghost behavior and scoring.
5. Game progression, menus, and highscores.
6. Testing, documentation, and deployment.

Optional improvements, such as sound effects and additional animations, were not prioritized because of the limited development time.

This allowed us to focus on delivering a functional game that meets the main requirements.

## 10. Related Documentation

Additional information about the development process is available in:

- `architecture.md` — Software structure and component relationships.
- `decisions.md` — Technical decisions and their justification.
- `risks.md` — Identified risks and mitigation measures.

The GitHub project board and repository history provide additional evidence of task allocation, development progress, and collaboration.
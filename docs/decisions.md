4. 11. 2026

-------------------------------------------------------------------
TASKS DIVISION WITHIN TEAM MEMBERS:
-------------------------------------------------------------------

structure                               jana
loader (cli, loader, configuration)     mickael
maze intergration, rendering            jana
...

-------------------------------------------------------------------
METHODS:
-------------------------------------------------------------------

Environment: uv

management method: GitHub Projects
because it include KanBan board, it is convenient to connect to github

comment line arguments: cli.py argparse
loader: use of datasets or pydantic


-------------------------------------------------------------------
DEPENDENCES
-------------------------------------------------------------------

pygame:

-----------------------------

# font
font = pygame.font.Font(None, 28)
text = font.render("SCORE: 1250", True, "white")
screen.blit(text, (10, 10))
=
mlx_string_put(mlx, win, 10, 20, 0xFFFFFF, "SCORE: 1250");

pygame.draw.circle(screen, "yellow", (100, 100), 12)


# in pygame we control the game loop. 
# in mlx the library controls the main loop:
while running:
    dt = clock.tick(60)
    # Process events
    # Update game
    # Draw everything
    pygame.display.flip()
=
mlx_loop_hook(mlx, update_game, game);
mlx_loop(mlx);
-----------------------------

python 3.10+
.python-version file controls which Python version uv prefers locally.
If need to develop and test specifically with Python 3.10, run:
uv python pin 3.10
uv sync
This helps catch Python 3.10 compatibility problems during development rather than at evaluation.

PEP8
style of source code, guide available in PEP 8 that most developers follow
https://peps.python.org/pep-0008/

flake8
There are many different linters available for Python. 
One of the most commonly used tools is called Flake8. 
Flake8 can be configured to perform all sorts of style checks on our code.

argparse
https://realpython.com/videos/python-argparse-overview/
https://www.scribd.com/document/834358015/Howto-Argparse


-------------------------------------------------------------------
NEXT MEETING:
-------------------------------------------------------------------
8. 11. 2026 - Monday
15. 11. 2026 - Monday

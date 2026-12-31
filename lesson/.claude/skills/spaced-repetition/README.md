# spaced-repetition

Anki-style review inside Claude Code. You add what you learn; it asks a few short questions right before you would forget them. The questions change every time, so you remember the concept instead of the card.

```txt
/spaced-repetition add idempotency keys    # record a topic, no questions
/spaced-repetition                         # review what is due (up to 2 concepts)
/spaced-repetition idempotency             # review one topic now
/spaced-repetition list                    # every card, next date, chance of recall today
```

**How it schedules.** [FSRS](https://github.com/open-spaced-repetition/py-fsrs), the open source scheduler available in Anki, brings a card back when your estimated chance of recalling it drops to 90%. Each concept gets a rating from your answers (Again, Hard, Good or Easy); name another one to change it.

**What keeps it light.** Up to 2 concepts per session, 2 short questions and 1 open one each; run it again for more; what is due comes before what is new. Topics you don't know yet wait in a learn queue, outside review.

FSRS was trained on fixed flashcards. Here the question varies, so treat the dates as a good estimate.

Needs Claude Code and Python 3.10+. The first run installs `fsrs` in `~/.cache/spaced-repetition/venv`. Your cards stay on your machine, in `~/.spaced-repetition/cards.json`.

Tests: `python3 scripts/test_sr.py`

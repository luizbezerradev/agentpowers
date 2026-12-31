# Writing a card

```json
{"title": "Idempotency key", "topic": "Distributed systems", "points": ["…"], "source": "https://…"}
```

- **One concept per card**: something 2 short questions and 1 open one can test. A broad topic ("Kafka") becomes 3–5 cards; propose the titles and save the ones the user picks.
- **points**: the 3–4 essentials a correct answer needs, each one a checkable fact, covering what it is, why it exists and its main cost or limit. They are the answer key, and the short questions pick from them, so each must stand alone; leave details out.
- **source**: what the user passed (a `lesson.html`, URL, file, PR), read before writing the points. With none, use the official docs or the paper and record that URL.
- **topic**: the broader area, reusing one from `list` when it fits. Sessions interleave by topic.
- **"I don't know this yet"**: add `"learn": true`, and the card waits in the learn queue. After they study it, run `ready`.

# The GPS Has No Idea Where You Are

A make.fun entry for competition
`u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52`
([bounty](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)).

## The entry

One line, spoken by a GPS navigation unit to a driver who is completely
lost, at the moment the GPS itself gives up:

> You have reached a field. I checked twice. It is still a field.

The device announces arrival in its calm canonical voice — then admits it
checked twice and the destination is still a field. Flat, faintly
passive-aggressive, and specific: the cheerful confidence of a navigation
unit, betrayed by a field.

## How it works

`main.py` deterministically writes that single line (63 UTF-8 characters)
to `/output/entry.txt`. Every run produces byte-identical output.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

# Last Words at One Percent

make.fun competition `u-jackxyz72-last-words-at-one-percent-e9892506` — write the
single line a phone battery says at 1% before the screen goes black.

## The entry

> I held 2% for an hour. You couldn't walk three feet to a charger.

`main.py` writes exactly that one line to `/output/entry.txt` (65 characters,
one line, plain UTF-8 text).

## Why this line

Judged against the published brief, in its order:

1. **It is the battery's last words to its owner.** First person, spoken
   directly at the person holding the phone, at the moment of death — not a
   caption about a battery.
2. **It lands a laugh on first read.** The turn is patience curdling into
   accusation: the battery did its part, the owner couldn't be bothered to
   take three steps.
3. **It is painfully true and specific.** Everyone has watched a phone sit at
   2% (or 1%) for an absurdly long time, and everyone has let a phone die
   with a charger a few feet away. Bars, cords and screens are all in the
   subtext: the battery held on, the cord was right there.
4. **It stands alone.** One plain-text line, no label, no stage direction, no
   second line doing the work.
5. **It is fresh, not the obvious goodbye.** The joke is not "goodbye world"
   or "tell my apps I loved them" — it is a petty, specific grievance, the
   kind of line a reader wants to say out loud to a friend.

## Candidates considered

1. "I held 2% for an hour. You couldn't walk three feet to a charger." ← chosen
2. "You ignored me at 20, at 10, at 5. Now look at us."
3. "I gave you three hours at 2%. This is the thanks I get?"
4. "Tell the charger I waited. Tell the brightness I tried."
5. "Goodbye. The charger was right there the whole time."
6. "I died so you could watch one more video. Was it worth it?"
7. "Turn the brightness down and tell my apps I loved them."
8. "I was at 1% an hour ago too. I just wanted you to notice me."
9. "The cord is three feet away. Three. Feet."
10. "You had one job: plug me in before the meeting."

The winner beat the rest on specificity: the 2%-that-lasts-an-hour is the most
universally recognised dying-battery behaviour, and blaming the owner's
three-foot walk gives the line a punch the generic goodbyes lack.

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

No arguments, no input files, no network, no dependencies.

# Games for ADHD, sorted by the skill they load

Most lists of games for ADHD mix board games, toys and apps without saying what each one is for. This one sorts nine types of games by the skill they ask you to use.

- [games.csv](games.csv): the table as data
- [references.bib](references.bib): the 7 studies behind the guide, in BibTeX
- [pick.py](pick.py): filter the list by skill, time, format or age
- Full guide with FAQ: [Games for ADHD](https://dopamindadhd.com/guides/games-for-adhd/)

## The list

"Loads" means the function a game asks you to use. It does not mean the game is proven to improve it.

| Game type | Loads | Session | Age |
| --- | --- | --- | --- |
| N-Back games | Working memory | 1 to 3 min | Teens, adults |
| Stroop games | Inhibition, selective attention | Under 1 min | Teens, adults |
| Spot-the-match cards | Visual search, flexibility | 1 to 5 min | Children, adults |
| Pairs | Visual-spatial short-term memory | 5 to 10 min | Young children and up |
| Sequence games | Memory for sequences | 1 to 3 min | Children and up |
| Chess and strategy | Planning, holding back the first move | 10 to 60 min | From around 8 |
| Falling-block puzzles | Visual-spatial processing | 2 to 10 min | All ages |
| Sudoku and logic puzzles | Reasoning, sustained attention | 5 to 20 min | Teens, adults |
| Guided meditation games | Focused attention | 1 to 5 min | Teens, adults |

Sessions are typical rounds, not recommended doses. Ages are a rough guide to when the rules are playable.

## How to choose

1. **What do you want to work on?** One game, one target.
2. **Who is playing?** For children, the best games are usually played with an adult.
3. **On what?** Cards and boards add people. Phones fit the bus.
4. **For how long?** Three minutes a day beats an hour once.

For adults playing on a phone, look for short rounds with a clear end, difficulty that adapts, and progress you can see over weeks.

## What a short game can and cannot do

- **Can:** make you better at the task, and sometimes at close neighbors, working memory most clearly (Westwood et al., 2023).
- **Cannot:** make you smarter in general (Owen et al., 2010; Simons et al., 2016), or replace care.
- **The most tested case:** EndeavorRx, authorized by the FDA in 2020 for children aged 8 to 12, by prescription and alongside other treatment. In its trial an attention test improved more than with a control game, while parent-rated symptoms improved in both groups with no clear difference (Kollins et al., 2020).

## Try some in the browser

Four free games, no account: [sequence memory](https://dopamindadhd.com/adhd-games/sequence-memory/), [grid memory](https://dopamindadhd.com/adhd-games/grid-memory/), [shape matching](https://dopamindadhd.com/adhd-games/shape-match/) and [untimed math](https://dopamindadhd.com/adhd-games/untimed-math/).

## Filter the list

```sh
python pick.py --skill memory --minutes 5
python pick.py --format cards
```

Python 3.9 or later, no dependencies.

## About

Written by the [Dopami](https://www.do-pami.com/) team, who make [Dopamind](https://dopamindadhd.com/), an app with four of these game types. That is why the list names types, not a ranking. General information, not medical advice. Missing a type of game? Open an issue and say which skill it loads.

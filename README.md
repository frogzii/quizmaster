# QuizMaster

A general knowledge quiz game built with **HTML, CSS, JavaScript and React**, written for a web technology course.
The whole game lives in one file: open `index.html` in a browser and play.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The game. All HTML, CSS, JavaScript and the question bank are inside it. Loads React and the fonts from a CDN, so it needs internet. |
| `index-offline.html` | The same game with React and the fonts built in. Works with no internet (about 320 KB). |
| `tools/build-offline.py` | Optional script that regenerates `index-offline.html` from `index.html`. |
| `rainbow-landscape.png` | Left over from the first version. The game no longer uses it. |

## Features

- **12 ready-made quizzes** with their own leaderboards: Cinema, Sport, Science & Discovery, World History, Geography, India, Arts & Letters, Technology, Nature & Table, the Visual Round, the Audio Round and the Grand Quiz.
- **Create your own quiz:** choose any mix of topics, the number of questions and an optional time limit per question.
- **Visual round:** flags and star patterns, drawn in code.
- **Audio round:** intervals, chords, modes, cadences and melodies, synthesised in the browser.
- **Results screen:** score, accuracy, total and average time, fastest and slowest answer, longest streak, a topic breakdown and a review of every answer.
- **Leaderboards:** only each player's best attempt is kept; ties are broken by total time. Three benchmark players (Grandmaster, Contender, Club standard) fill the boards.
- **Backgrounds:** 15 presets (gradients, solid colours, patterns) or upload your own picture.
- **Music:** an ambient score generated in code, with a music-note button to turn it on or off. The same button controls the sound effects.
- **Keyboard:** keys 1-4 pick an answer.
- **Buy me a coffee:** a joke button at the bottom of the home screen. It takes no money; it opens a rickroll video in a new tab.

About 580 questions, from friendly to testing. Questions you have already played are held back until you have seen the rest of that topic.

## How to run

Double-click `index.html` (or `index-offline.html`). No installation, server or build step is needed.

Your name, background, music setting and leaderboard scores are saved in the browser (`localStorage`), so they stay on that device and browser only.

## How the code is organised

Everything is in `index.html`, in this order:

1. **`<head>`**: page settings, the font and library links, and the `<style>` block with all the CSS.
2. **`<div id="root">`**: an empty box that React fills.
3. **The script**, in five marked parts:
   1. **Data**: topics, the question bank, the quizzes, the benchmark players and the backgrounds.
   2. **Algorithms and helpers**: shuffling, drawing questions, statistics and leaderboard logic.
   3. **Sound**: music, sound effects and audio questions, made with the Web Audio API.
   4. **Screens**: the React components (`Home`, `Setup`, `Quiz`, `Result`, `Board`, `BgPicker`, plus `Timer`, `Flag`, `Sky` and `Media`).
   5. **App**: the main component that decides which screen to show.

### Technologies

- **React 18** builds the screens out of components. `useState` remembers values and redraws the screen when they change; `useEffect` runs code after a screen appears.
- **htm** lets us write HTML-like markup inside JavaScript (like JSX) without a build step, so there is nothing to install or compile.
- **CSS** handles the layout (grid and flexbox), the colours, the chunky game look and every animation.
- **Web Audio API** creates all sound from oscillators, so there are no audio files to download.
- **SVG** draws the flags, the star patterns and the timer.

### Algorithms and data structures

| Idea | Where it is used |
| --- | --- |
| Fisher-Yates shuffle | `shuffle()` mixes the answer options fairly. |
| Partial Fisher-Yates | `draw()` picks `k` questions out of `n` with only `k` swaps. |
| Set | `draw()` remembers which questions you have already seen (fast "have I seen this?" checks). |
| Hash map (object) | Questions are grouped by topic; each leaderboard maps a player name to their best result. |
| Comparator | `better()` and `cmp()` rank players: higher score first, then lower total time. |
| Single pass | `getStats()` computes every result statistic in one loop over the answers. |

### Performance

- React, htm and the fonts are pinned to exact versions with integrity hashes, so the browser can cache them and verify them.
- Fonts load without blocking the first paint, and the page shows a title while React starts.
- The timer bar shrinks with a CSS animation, so no JavaScript runs every frame; only the number updates.
- Components that do not change are wrapped in `memo`, and the leaderboard sorts only when its data changes.
- Uploaded backgrounds are shrunk before saving, and the audio pauses when the tab is hidden.

## Adding questions

The question bank is a plain text block inside `index.html` (search for `const RAW`). **One line is one question:**

```
topic|question|correct answer|wrong answer|wrong answer|wrong answer
```

- The correct answer always comes third; the game shuffles the options.
- Topic codes: `cin` cinema, `mus` music, `spo` sport, `sci` science, `spa` space, `tec` technology, `his` history, `geo` geography, `ind` India, `lit` literature and art, `nat` nature, `foo` food, `vis` visual, `aud` audio.
- Do not use the `|` character inside the text.
- A question can start with a picture or sound tag:
  - `[flag h:#000,#DD0000,#FFCE00]` draws a flag (`h` horizontal stripes, `v` vertical stripes, `d` a disc, `n` a Nordic cross; `colour*2` doubles a stripe's width).
  - `[sky orion]` draws a star pattern defined in the `SKY` table.
  - `[audio 90;60:1 67:2]` plays notes: the number is the tempo, then MIDI note numbers with their length in beats, `+` joins notes into a chord and `r` is a rest.

## Rebuilding the offline file

After editing `index.html`, regenerate the offline copy (needs Python and internet once):

```
python tools/build-offline.py
```

## Notes

- The questions were written with AI help and have only been partly checked against sources. Please verify any fact you plan to present.
- The Visual and Audio rounds need no internet once the page is loaded.

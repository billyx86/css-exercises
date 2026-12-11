# CSS Exercises

[![Validate Exercise Set](https://github.com/billyx86/css-exercises/actions/workflows/validate.yml/badge.svg)](https://github.com/billyx86/css-exercises/actions/workflows/validate.yml)

These exercises are a series of CSS related tasks intended to complement the HTML and CSS content on The Odin Project (TOP). They should only be done when instructed during the course of the curriculum.

When doing these exercises, please use all the documentation and resources you need to accomplish them. You are _not_ intended to have any of this stuff memorized at this point. Check the docs, use Google, do what you need to do (besides checking the solutions) to get them done.

## Contributing

If you have a suggestion to improve an exercise, an idea for a new exercise, or notice an issue with an exercise, please feel free to open an issue after thoroughly reading our [contributing guide](https://github.com/TheOdinProject/theodinproject/blob/main/CONTRIBUTING.md) in our main TOP repo.

## How To Use These Exercises 

1. Fork and clone this repository. To learn how to fork a repository, see the GitHub documentation on how to [fork a repo](https://docs.github.com/en/get-started/quickstart/fork-a-repo). 
    * Copies of repositories on your machine are called clones. If you need help cloning to your local environment you can learn how from the GitHub documentation on [cloning a repository](https://docs.github.com/en/github/creating-cloning-and-archiving-repositories/cloning-a-repository-from-github/cloning-a-repository).
2. Go to an exercise directory and open the HTML file in your browser. You can either open the file directly, or use something like VSCode's Live Server extension.
3. For each exercise, read the README thoroughly before starting any work.
    * Each README has a "Self Check" list. Use this to make sure you haven't missed any important details in your implementation.
4. Make your edits in the `index.html` and/or the `style.css` files in order to make the output in your browser look like the Desired Outcome image(s). 
    * Depending on the instructions of the exercise, you may only need to make edits in one of these files.
5. Once you successfully finish an exercise, check TOP's solution to compare it with yours. 
   * You should not be checking the solution for an exercise until you finish it!
   * Keep in mind that TOP's solution is not the only solution. If your solution differs wildly from TOP's solution (and still passes the self-check criteria), feel free to ask about it in the chatroom.
6. Do not submit your solutions to this repo, as any PRs that do so will be closed without merging.

## Some Hints
- The official solutions put all changes at the _end_ of the CSS file, which may duplicate some selectors (e.g. there might be a `body {}` in the given CSS, and another `body {}` in the solution). When you are working on an exercise, it is best practice to add your CSS to existing selectors instead of duplicating them at the end of the file. We're sacrificing this best practice in our official solutions to make it extra clear to you what things we changed to solve the exercise.
- Unless listed in the self-check section, do not worry about getting the exact pixel value for things like margin, padding and font-size. These exercises are intended to test your knowledge of CSS, not your ability to guess that a screenshot is using `font: sans-serif bold 16px`, or that the margin is _exactly_ `42px`.
- You may need to add some elements to your HTML to get things into the right spot. (For the first few exercises we make it explicit when this needs to happen.)
- You may need to add more selectors to your CSS file. The first few exercises have almost everything already done for you, but as you progress you'll find that you need to add more and more to get the correct result.

## Exercise index

This repository contains **20 exercises** across **5 categories**:

### animation (2)
- [`01-button-hover`](animation/01-button-hover) — Button Hover
- [`02-pop-up`](animation/02-pop-up) — Popup

### flex (7)
- [`01-flex-center`](flex/01-flex-center) — CENTER THIS DIV
- [`02-flex-header`](flex/02-flex-header) — A Basic Header
- [`03-flex-header-2`](flex/03-flex-header-2) — Another common header style
- [`04-flex-information`](flex/04-flex-information) — A very common website feature
- [`05-flex-modal`](flex/05-flex-modal) — A common 'modal' style
- [`06-flex-layout`](flex/06-flex-layout) — An entire page!
- [`07-flex-layout-2`](flex/07-flex-layout-2) — The Holy Grail of Layout

### foundations (6)
- [`01-css-methods`](foundations/01-css-methods) — Methods for Adding CSS
- [`02-class-id-selectors`](foundations/02-class-id-selectors) — Class and ID Selectors
- [`03-grouping-selectors`](foundations/03-grouping-selectors) — Grouping Selectors
- [`04-chaining-selectors`](foundations/04-chaining-selectors) — Chaining Selectors
- [`05-descendant-combinator`](foundations/05-descendant-combinator) — Descendant Combinator
- [`06-cascade-fix`](foundations/06-cascade-fix) — Cascade Fix (specificity and rule order)

### grid (3)
- [`01-grid-layout-1`](grid/01-grid-layout-1) — The Holy Grail Layout with Grid
- [`02-grid-layout-2`](grid/02-grid-layout-2) — Responsive Holy Grail Layout with Grid
- [`03-grid-layout-3`](grid/03-grid-layout-3) — Holy Grail Mockup with Grid

### margin-and-padding (2)
- [`01-margin-and-padding-1`](margin-and-padding/01-margin-and-padding-1) — Margin and Padding practice
- [`02-margin-and-padding-2`](margin-and-padding/02-margin-and-padding-2) — Margin and Padding #2

## Validating locally

Run the structural validator (Python 3 standard library only, no extra packages required) to verify required files, HTML structure, and local HTML/CSS references across all 20 exercises:

```bash
python3 scripts/validate-exercises.py
```

# A2Zacademy

Code and slides for my YouTube series. Each episode has its own folder, with Jupyter notebooks in `code/` and the slides as a PDF in `presentation/`.

| Series | Episode | Topic |
|:--|:--|:--|
| AI for Science | [01](AI-for-Science/01-ODE-PDE-Solvers) | Neural networks as differential equation solvers, based on Lagaris, Likas & Fotiadis ([arXiv:physics/9705023](https://arxiv.org/abs/physics/9705023)) |

## Running the notebooks

The Python environment is managed with [uv](https://docs.astral.sh/uv/):

```bash
uv sync               # create the environment
uv run jupyter lab    # then open a notebook in an episode's code/ folder
```

The figures use LaTeX for text when it is installed, and matplotlib's built-in renderer otherwise. Results can differ slightly on other machines or with other versions of PyTorch.

## Shared code

`_shared/mathscode/` is a small package used by all episodes: the figure style and plotting helpers.

## Acknowledgements

Episode 01 is based on the paper by I. E. Lagaris, A. Likas and D. I. Fotiadis, “Artificial Neural Networks for Solving Ordinary and Partial Differential Equations” ([arXiv:physics/9705023](https://arxiv.org/abs/physics/9705023)).

This work is made with excellent open-source software, and I am grateful to its authors and communities:

- **Notebooks:** [PyTorch](https://pytorch.org), [NumPy](https://numpy.org), [pandas](https://pandas.pydata.org), [Matplotlib](https://matplotlib.org) and [Jupyter](https://jupyter.org), with the environment managed by [uv](https://docs.astral.sh/uv/).
- **Slides:** [Slidev](https://sli.dev) with the [Neversink](https://github.com/gureckis/slidev-theme-neversink) theme, [KaTeX](https://katex.org) for the equations, and the [Inter](https://rsms.me/inter/) typeface.
- **Animations:** [Manim Community](https://www.manim.community) for the mathematical animations, rendered with [FFmpeg](https://ffmpeg.org) and LaTeX.

## License

[MIT](LICENSE)

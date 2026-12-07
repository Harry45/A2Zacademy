# A2Zacademy

Code and slides for my YouTube series. Each episode has its own folder, with Jupyter notebooks in `code/` and the slides as a PDF in `presentation/`.

| Series | Episode | Topic |
|:--|:--|:--|
| Maths & Code | [01](Maths-and-Code/01-ODE-PDE-Solvers) | Neural networks as differential equation solvers, based on Lagaris, Likas & Fotiadis ([arXiv:physics/9705023](https://arxiv.org/abs/physics/9705023)) |

## Running the notebooks

The Python environment is managed with [uv](https://docs.astral.sh/uv/):

```bash
uv sync               # create the environment
uv run jupyter lab    # then open a notebook in an episode's code/ folder
```

The figures use LaTeX for text when it is installed, and matplotlib's built-in renderer otherwise. Results can differ slightly on other machines or with other versions of PyTorch.

## Shared code

`_shared/mathscode/` is a small package used by all episodes: the figure style and plotting helpers.

## License

[MIT](LICENSE)

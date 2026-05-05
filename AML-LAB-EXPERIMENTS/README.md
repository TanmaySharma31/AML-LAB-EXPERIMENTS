# AML Lab Experiments

Collection of AML lab experiments organized by experiment number. Each folder contains a notebook or script for that lab.

## Contents

| Experiment | Files |
| --- | --- |
| EXP 1 | HousePricePrediction.xlsx, lab1.py |
| EXP 2 | lab2.ipynb |
| EXP 3 | lab3.ipynb |
| EXP 4 | lab4.py, MnistDATA.ipynb |
| EXP 5 | Exp-5 Email spam.ipynb |
| EXP 6 | lab6.ipynb |
| EXP 7 | lab7.py |
| EXP 8 | lab8.ipynb |
| EXP 9 | lab9.py |
| EXP 10 | Exp-10 Heart_Disease.ipynb |
| EXP 11 | lab11.py |

## How to run

Pick an experiment folder and open the notebook or run the Python script.

### Notebooks

- Open the `.ipynb` file in Jupyter Notebook or VS Code.
- Run all cells.

### Python scripts

- Open a terminal in the experiment folder.
- Run: `python labX.py` (replace `X` with the lab number).

## Notes

- Some notebooks may require common ML libraries (numpy, pandas, matplotlib, scikit-learn).
- Data files are stored alongside the corresponding experiment where applicable.

---

Repository ready for GitHub:

- This repository contains AML lab experiments. Each `EXP X` folder includes the data and a runnable script or notebook.
- To publish on GitHub as a public repository, create a new repository on your GitHub account and follow the push steps below.

Quick push example (run in the repository root `AML-LAB-EXPERIMENTS`):

```bash
# set your git identity (optional but recommended)
git config user.name "Your Name"
git config user.email "you@example.com"

# initialize if this folder is not a git repo yet
git init
git add .
git commit -m "Initial commit - AML lab experiments"

# add remote (replace URL with your repo)
git remote add origin https://github.com/<your-username>/<your-repo>.git

# push main branch (create main if necessary)
git branch -M main
git push -u origin main
```

If you have the GitHub CLI (`gh`) configured and authenticated you can create a public repo and push in one step:

```bash
gh repo create <your-username>/<your-repo> --public --source=. --remote=origin --push
```

If you want me to run the push for you, provide the repository URL (or authorize `gh`) and confirm, and I'll execute the git commands locally.

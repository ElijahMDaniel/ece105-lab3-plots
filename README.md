# ECE105 Lab 3 Sensor Plots

This project generates synthetic temperature data for two sensors and saves a combined visualization figure with scatter, histogram, and box-plot views.

## Installation

Activate your `ece105` conda environment, then install dependencies with either `conda` or `mamba`:

```bash
conda activate ece105
conda install numpy matplotlib
```

Or:

```bash
conda activate ece105
mamba install numpy matplotlib
```

## Usage

Run the script from this directory:

```bash
python generate_plots.py
```

## Example output

The script saves one image file:

- `sensor_analysis.png` — a 1x3 figure containing:
  - a scatter plot of Sensor A and Sensor B temperatures vs. time,
  - an overlaid histogram of both sensor temperature distributions with mean markers,
  - a side-by-side box plot with an overall-mean reference line.

## AI tools used and disclosure

- In this lab, I used the GitHub Copilot CLI to assist creating code and documentation. I used the explain first method outlined in the directions to write intent comments first and then used the CLI to develop the code based on those comments. Outputs were reviewed through both the AI and myself. The AI would occasionally ask to verify the code after it was implemented. Also, I would read the code before copying it into the file and see if there were any obvious errors that I would ask it to then fix.  

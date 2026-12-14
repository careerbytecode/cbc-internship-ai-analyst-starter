# Day 6: Pivot tables

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day6.png)

> How: open Day 6 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day6.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- A pivot = rows by one thing, columns by another, a number in each cell
- Totals at the end of each row and column
- Same idea as a pivot in Google Sheets or Excel

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-analyst` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-analyst.git` (first time only), then `%cd cbc-internship-ai-analyst` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-06` (it is fine if it is already there).
3. Make the file `day-06/pivot.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-06/pivot.py`. Colab: start a new cell with the line `%%writefile day-06/pivot.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-06/pivot.py`. Colab: `!python day-06/pivot.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day6.png`.
6. Make the same pivot in Google Sheets from data/sales_clean.csv and paste a screenshot in README.
7. Finish `day-06/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day6.png` and add the line `![output](output_day6.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 6: Pivot tables"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-ai-analyst/tree/main/day-06 and check your files are there. Copy that address, paste it in the Day 6 box below and press Send. Day 7 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-analyst` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Build a month by category pivot of your practice shop with totals and find the fastest growing category.

## Run
```
python day-06/pivot.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>

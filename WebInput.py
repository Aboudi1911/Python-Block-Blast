import webbrowser
from html import escape
from pathlib import Path

#Kept next to the code, wherever the game is started from
TABLE_FILE = Path(__file__).with_name("table.html")

#FR13, EU1: Generate HTML table and open it in the browser
def viewWeb(recordArray):
    #Open an HTML file for writing
    with open(TABLE_FILE, "w", encoding="utf-8") as fileout:
        #Write the basic HTML structure with the table
        fileout.write("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Highscores</title>
    <style>
        body {
            margin: 0;
            min-height: 100vh;
            background: linear-gradient(#00665E, #004A44);
            color: white;
            font-family: Arial, sans-serif;
        }
        h1 {
            margin: 0;
            padding: 40px 0 24px;
            text-align: center;
            font-size: 50px;
            font-family: Impact, Haettenschweiler, "Arial Black", sans-serif;
        }
        table {
            border-collapse: collapse;
            width: 90%;
            max-width: 420px;
            margin: auto;
        }
        th, td {
            border-bottom: 1px solid rgba(255, 255, 255, 0.3);
            padding: 10px;
            text-align: center;
        }
    </style>
</head>
<body>
    <h1>Highscores</h1>
    <table>
        <tr><th>Rank</th><th>Name</th><th>Score</th></tr>
""")

        #Add the records to the table. Names are escaped as the player can type anything
        records = [score for score in recordArray if score.user is not None]
        for rank, score in enumerate(records, start=1):
            fileout.write(f"        <tr><td>{rank}</td><td>{escape(score.user)}</td><td>{score.score}</td></tr>\n")

        #Close the HTML structure
        fileout.write("""    </table>
</body>
</html>
""")

    #Open the HTML file in the default web browser
    webbrowser.open(TABLE_FILE.as_uri(), new=2, autoraise=True)

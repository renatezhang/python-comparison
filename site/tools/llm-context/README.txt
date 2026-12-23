CONTEXT FOR YOUR PERSONAL LLM
Course "Python Libraries for Data Visualization": Matplotlib, Seaborn, Plotly, Altair, Bokeh

These files give an AI assistant (an LLM, such as ChatGPT, Claude, Gemini or Copilot) the content
of the course, so that its answers and its code fit what you read on the website.


HOW TO USE IT
1. Unzip this file (Windows: right-click, "Extract All").
2. Start a new chat and attach the file  all-in-one.md
   If the file is too long for your assistant, attach these three files instead:
   00_start-here.md, 01_choose-a-library.md, and the file of your library from the folder "libraries".
   For questions about your own data, add 03_your-own-data.md.
3. Copy the text below into the chat, choose A, B or C, and add your question.

   ---------------------------------------------------------------------------
   Read the attached course files first and follow 00_start-here.md
   (in all-in-one.md, it is the first part).
   How I want you to help me:  A / B / C
     A = write the complete code, with a short explanation
     B = guide me step by step, so that I learn to write it myself
     C = explain and advise only, without code
   My question: ...
   ---------------------------------------------------------------------------

   You can change your choice at any time, for example: "Switch to B."


EXAMPLE QUESTIONS
* I have a table with 300 patients, their age, treatment and blood pressure. Which library should I
  use for a figure in a paper?
* Draw a scatter plot of my data with Plotly and save it as a web page. My columns are: ...
* My colleague should be able to select points in one chart and see the others change, in a file that I
  send by e-mail. Which library can do this?
* Explain the code of Step 2 in the Altair notebook line by line.
* I get this error message: ... What does it mean?


WHAT HELPS THE ASSISTANT
* The names of your columns, and two or three example rows (invented values are fine).
* What the chart should show, and who will see it: a paper, slides, a website, or only you.
* The complete error message, if something does not work.


PLEASE NOTE
* Do not paste confidential or personal data into an AI assistant. Column names and invented rows are
  usually enough.
* AI assistants make mistakes. Run the code, and compare the numbers in the chart with your table.
* The notebooks that you can run are not in this file. Download them on the website, on the pages of
  each library.


WHAT IS IN THIS FOLDER
all-in-one.md              everything below in one file
00_start-here.md           instructions for the assistant
01_choose-a-library.md     comparison of the five libraries, sharing, exporting
02_example-dashboard.md    the astronaut data and the dashboard built in every library
03_your-own-data.md        from the example to your own table, with short code for every library
libraries/                 one file per library: when to use it, code, sharing, limits

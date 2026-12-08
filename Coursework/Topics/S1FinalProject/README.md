# Topics in Computer Science: AI Final Exam Project

## Your challenge

Design, build, and evaluate a project that uses artificial intelligence to answer a question, make a prediction, recognize a pattern, or make decisions. This project serves as your final exam: it is your opportunity to show what you can build and explain using the tools you have learned.

You choose the topic and the AI approach. You may use machine learning, reinforcement learning, Q-learning, or another AI approach that you can explain and evaluate. You are not required to use every AI method from class.

Your project must use **pandas, NumPy, and matplotlib in meaningful ways**. A small, understandable project with thoughtful evaluation is stronger than a large project you cannot explain.

## What you have to build on

This year, you have worked with pandas, NumPy, matplotlib, MNIST, CIFAR-10, reinforcement learning with Stable Baselines3, and basic Q-learning. You may extend that work or explore something new.

Possible directions include:

- Trian an image classifier and investigate which images it gets wrong.
- Use a tabular dataset to predict a category or numerical value.
- Train an agent with Stable Baselines3 and compare its performance with a random agent.
- Build a small game or simulation and teach a Q-learning agent to make decisions.
- Compare two models, training settings, or reward systems on the same task.
- Explore another AI idea with a measurable goal and an evaluation plan.

These are starting points, not a required menu. Choose a scope that works with your available time and computer. You do not need a large dataset, expensive hardware, or a paid service.

## Project requirements

### 1. Define a clear goal

Explain what your project does, why you chose it, and how you will decide whether it works. Identify your dataset or environment and the AI method you will use.

Choose at least one measurable outcome, such as prediction accuracy, prediction error, average reward, success rate, or steps needed to complete a task. For another AI approach, define a consistent way to test its output.

### 2. Use all three required libraries meaningfully

| Library | Required evidence | Examples |
| --- | --- | --- |
| **pandas** | Organize, inspect, clean, or summarize data in a DataFrame as part of your investigation. | Prepare a dataset, analyze prediction errors, or summarize episode logs by training setting. |
| **NumPy** | Perform an explicit numerical or array operation that supports your project. | Normalize inputs, reshape observations, update a Q-table, calculate statistics, or compare arrays of results. |
| **matplotlib** | Create at least two useful plots that help explain your data, training, or results. | Learning curves, error distributions, reward comparisons, or a labeled confusion matrix. |

Importing a library without using it **does not** count. A library used only behind the scenes by another package does not count. Be ready to point to your own use of each library and explain its purpose.

Give plots clear titles, axis labels, units where appropriate, and legends when needed. Include a short explanation of what each plot shows and what you learned from it. Two versions of the same plot count only if the comparison adds useful information.

### 3. Build and evaluate an AI system

Your project must contain a working AI component. A report about AI or an interface that only forwards prompts is not sufficient on its own.

- Establish a **baseline**: a simple reference such as random actions, a majority-class prediction, a simple model, or the original tutorial configuration.
- Make at least one meaningful change or comparison and evaluate it against that baseline using the same measurement method.
- Explain what your results suggest, including failures and limitations. Your project does not have to beat the baseline to be successful.

Match your evaluation to your approach:

- **Supervised learning:** Keep evaluation examples separate from training examples. Explain your split, and do not repeatedly tune your model using the final test set.
- **Reinforcement learning or Q-learning:** Evaluate across multiple episodes and report how many you ran. Compare average performance and show or discuss how much results vary. Distinguish evaluation results from training rewards.
- **Other AI approaches:** Use a defined set of test cases, consistent success criteria, and a clear comparison. Document those choices so someone else can repeat your evaluation.

### 4. Make the work your own

**Tutorials are allowed.** You may use documentation, starter code, existing models, and AI assistance, but you must acknowledge them and understand the work you submit.

For any tutorial or substantial borrowed code:

- Identify the source with a link and describe what you used.
- Clearly identify what you changed or added.
- Make a meaningful adaptation, such as a new dataset or environment, a different reward design, a model comparison, additional error analysis, or an experiment that tests a question.
- Explain the important parts of the resulting code in your own words.

Changing names, colors, or formatting alone is not a meaningful adaptation. A parameter change can be meaningful when you explain why you chose it and analyze its effect.

If you use an AI assistant, identify the tool, summarize how it helped, and describe how you checked its suggestions. You remain responsible for the code, claims, and explanations you submit.

### 5. Make the project reproducible

A classmate or your teacher should be able to follow your instructions to run the project or reproduce its evaluation.

- Use clear file names and relative paths rather than paths that work only on your computer.
- List the Python version and required packages, including package versions when practical. A `requirements.txt` file is one convenient option.
- Provide exact run steps, including the order of scripts or notebook cells.
- Include permitted data files or give the source link and download/preparation instructions.
- Record important settings, such as training duration, number of episodes, model settings, and random seeds when supported. Exact results may still vary.
- State the approximate runtime and any special hardware or internet requirements.
- If full training takes too long for a demonstration, provide a short evaluation path and any saved model or Q-table it needs. Also explain how you produced that saved result.
- Restart and run your notebook from top to bottom, or test your scripts using your written instructions, before submitting.

Use public, permitted, or self-created data. Do not submit passwords, API keys, private personal information, or files you do not have permission to share.

## What to submit

Submit one organized project folder or ZIP containing the following:

| Deliverable | What it must include |
| --- | --- |
| **Project overview and run guide** (`README.md`) | Project question, AI approach, dataset/environment source, file guide, setup and run instructions, approximate runtime, and a brief results summary. |
| **Source code** | All necessary Python scripts or notebooks, with readable names and comments explaining important choices. Include required settings and dependency information. |
| **Results and evidence** | At least two matplotlib plots with interpretations, the baseline comparison, your evaluation measurements, and the data or logs needed to support those results. These may appear in a notebook or a separate results file. |
| **Reflection** | A short written response to the prompts below, in your README or a separate document. Aim for about 400–600 words; clear, specific thinking matters more than word count. |
| **Sources and assistance** | Links and brief acknowledgments for datasets, tutorials, borrowed code, models, documentation, and AI assistance. This may be a section of your README. |
| **Supporting files** | Any permitted data, saved model, Q-table, or other file needed for your documented run path—or clear instructions to obtain it. |

Keep results visible in your submission even if training cannot be rerun during the demonstration. Do not include an entire virtual environment or unnecessary large files.

## Reflection

Respond to each prompt using specific evidence from your project:

1. What did you try to accomplish, and why did you choose this approach?
2. How did you use pandas, NumPy, and matplotlib? Explain one important contribution from each.
3. What did you adapt or create yourself? How did any tutorials or AI assistance contribute?
4. What did your baseline comparison and plots reveal? Include at least one numerical result.
5. What problem or unexpected result did you encounter, and how did you investigate it?
6. What are the limitations of your system? Consider reliability, data quality, bias, privacy, or possible misuse where relevant.
7. What would you try next, and why?

## Demonstration and explanation

Prepare a **2-3 minute demonstration** of your project. Show a working example or short evaluation, highlight your results, and explain your decisions. Be ready to:

- State your question and describe how the AI system works.
- Show where you meaningfully used each required library.
- Explain your baseline, your adaptation or experiment, and the evidence you collected.
- Walk through an important section of code and answer questions about it.
- Discuss a limitation and a reasonable next step.

Have saved plots and results available as a backup if a live run fails. A polished presentation does not replace understanding your code and results.

## Grading rubric — 100 points

| Category | Points | Full-credit evidence |
| --- | ---: | --- |
| **Goal and project design** | 10 | Clear, feasible question; suitable AI approach; identified data/environment; measurable success criteria. |
| **AI implementation and understanding** | 20 | Working AI component; sensible implementation; readable code; accurate explanation of how the important parts work. |
| **Meaningful use of required libraries** | 20 | pandas supports data analysis (7); explicit NumPy operations support computation (7); at least two clear, useful matplotlib plots include interpretations (6). |
| **Evaluation and reasoning** | 20 | Fair baseline comparison; appropriate testing for the approach; numerical evidence; thoughtful interpretation of results, variation, and limitations. |
| **Adaptation and attribution** | 10 | Meaningful student contribution or adaptation; clear distinction between borrowed and original work; complete source and assistance acknowledgments. |
| **Reproducibility and organization** | 10 | Complete, organized files; usable setup and run instructions; documented dependencies, data, and settings; accessible evidence of results. |
| **Reflection and demonstration** | 10 | Specific, honest reflection (5); clear demonstration and accurate answers showing understanding (5). |
| **Total** | **100** | |

Within each category, strong and complete evidence earns full credit. Mostly complete work with minor gaps earns most of the points; partial or unclear evidence earns partial credit; missing evidence earns no credit for that portion. Grades reflect the quality of your work, understanding, and investigation—not simply the highest accuracy or reward. An unsuccessful experiment can earn strong marks when it is implemented carefully and analyzed honestly.

## Suggested workflow

1. Choose a manageable question, dataset or environment, and AI approach.
2. Write your goal and evaluation plan before doing extensive training.
3. Get a small baseline working and save its results.
4. Make a meaningful adaptation or run a focused comparison.
5. Use pandas and NumPy to analyze the results and matplotlib to explain them.
6. Write your reflection and source acknowledgments.
7. Test the run instructions and practice your demonstration.

## Final checklist

- [ ] My project has a clear AI goal and a working AI component.
- [ ] I meaningfully use pandas, NumPy, and matplotlib and can explain each use.
- [ ] I include at least two useful, labeled plots with interpretations.
- [ ] I compare a baseline with a meaningful change using appropriate evaluation.
- [ ] I support my conclusions with results, including numerical evidence.
- [ ] I identify my own contributions and acknowledge sources and assistance.
- [ ] My files and instructions allow someone else to run or evaluate the project.
- [ ] I include my reflection and am prepared to demonstrate and explain my work.

**Deadline and submission location:** Follow the instructions provided by your teacher.

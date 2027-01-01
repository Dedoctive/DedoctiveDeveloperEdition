"""Runs Tutorial-2 once for each number in our own data, answering its form from code."""
from dedoctive import WorkflowRun

for quantity in (10, 25):
    run = WorkflowRun("Tutorial-2")
    run.start()
    while run.form:
        print(f"{run.form['name']} asks for {list(run.form['schema']['properties'])}")
        run.answer({"scriptInputValue": quantity})
    print(f"{quantity} gives {run.data['result']}")

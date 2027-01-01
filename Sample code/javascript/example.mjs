// Runs Tutorial-2 once for each number in our own data, answering its form from code
import { WorkflowRun } from "./dedoctive.mjs";

for (const quantity of [10, 25]) {
  const run = new WorkflowRun("Tutorial-2");
  await run.start();
  while (run.form) {
    console.log(`${run.form.name} asks for ${Object.keys(run.form.schema.properties)}`);
    await run.answer({ scriptInputValue: quantity });
  }
  console.log(`${quantity} gives ${run.data.result}`);
}

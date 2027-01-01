<p align="center">
  <a href="https://dedoctive.ai">
    <img src="images/logo.png" alt="Logo" height="120">
  </a>
  <h3 align="center">Dedoctive Developer Edition</h3>
  <p align="center">
    Design, run and test agentic BPMN workflows on your own computer.
  </p>
</p>

##

> [!IMPORTANT]
> **The Developer Edition can't be downloaded at the moment.** We have withdrawn its Docker image, so the steps below won't work yet. They are for a new version, which is on its way.

Dedoctive is a hybrid workflow environment that combines the predictability of BPMN with the adaptability of Agentic AI. While traditional BPMN systems offer simple, fixed processes, they often lack flexibility. Conversely, Agentic AI can solve problems independently using various tools but can be unpredictable and may lack the ability to request user input mid-process.

#### Dedoctive combines these approaches, allowing for:
- **Hybrid Workflows**: Blending structured steps with flexible, AI-driven decision-making.
- **Interactive Agents**: Enabling agents to request real-time information from users via forms.
- **Unified Design**: Managing both traditional and AI-driven processes within a single environment.

<p align="center">
    <img src="images/image.png" alt="Image of the workflow designer" height="400" />
</p>

### Links
- [Demo videos](https://www.youtube.com/playlist?list=PLIqRgfm8ie6v1riiHlh_-Njp94QwL9jTh): what Dedoctive can do, from hazard analysis to planning applications
- [Tutorial videos](https://www.youtube.com/playlist?list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) and the [written guide](Dedoctive%20Tutorials.pdf): how to build workflows yourself
- [Dedoctive website](https://dedoctive.ai/)

## What you get

One Docker image with everything you need to design, test and use workflows on your own computer:
- **Dedoctive Designer**, where you design, run and debug workflows.
- **Dedoctive UI**, where people use the workflows you publish.
- **Dedoctive Deduction**, the server that runs them.
- **Dedoctive-Creator**, a workflow that writes workflows from your description.
- **Thirteen tutorials**, ready to open in Designer.

This repository adds the setup files, the written guide and [sample files](Sample%20files) to try your workflows with.

It runs in development mode, with these limits:

| | |
| --- | --- |
| Users | 3 |
| Workflow runs | 50 a day, counted from midnight to midnight UTC |
| Workflows you publish from Designer | Only you can run them |
| Each version | Starts new runs for about six months, then needs updating. The apps show the last day |

A licence key lifts these limits on the same installation and keeps your work. [Ask us for one](https://dedoctive.ai/enquire/). [LICENSE.txt](LICENSE.txt) says what you may use the Developer Edition for.

## Before you start

- Install [Docker](https://docs.docker.com/get-started/get-docker/), and start it. On Windows or a Mac, that is Docker Desktop.
- For workflows with AI steps, have an API key from at least one model provider: [Anthropic](https://console.anthropic.com/), [OpenAI](https://platform.openai.com/), [Google Gemini](https://aistudio.google.com/) or [Mistral](https://console.mistral.ai/). The provider charges you for what your workflows use.

## Start it

The steps are the same on Windows, Mac and Linux.

1. Download this repository: choose **Code**, then **Download ZIP**, and unzip it. Or run `git clone https://github.com/Dedoctive/DedoctiveDeveloperEdition.git`.
2. In its folder, copy `.env.template` to a new file named `.env`.
3. Read [LICENSE.txt](LICENSE.txt). If you accept it, set `ACCEPT_LICENSE=yes` in `.env`.
4. Add your API keys to `.env`, on one line: `API_KEYS={'anthropic':'your-key'}`. The other providers are `openai`, `gemini` and `mistral`. Or leave it empty: the first time you run a workflow with an AI step, Designer asks for your key, tests it and uses that provider's models. You can change your keys in Dedoctive UI: from the account menu choose **Admin**, then **Provider keys**. If you add a second provider's key, select it under **Profiles** and choose **Use this profile** to use its models instead.
5. Open a terminal in the folder and run:

   ```
   docker compose up -d --wait
   ```

   The first time, it downloads the image, which takes a few minutes. On Windows you can run `./runDev.ps1` in PowerShell instead, which also shows what is wrong if it can't start. If Windows blocks the script, use the command above.
6. Open Designer at http://localhost:4000. Dedoctive UI is at http://localhost:3000. You don't need to sign in.

If it doesn't start, `docker compose logs` says why.

## Build a workflow with the assistant

You describe the workflow in plain English, and the assistant writes it. You need an API key. This example takes about four to six minutes, and your provider charges about $1 for it.

1. In Designer, choose **New workflow**, name it Expense-Claim-Check, and choose **Create**.
2. Choose **Open Assistant**, then **Start conversation**, and paste this:

   > The user enters their name and uploads a claim as a CSV or TSV file with the columns date, category and amount. Read the file tolerantly: commas, semicolons or tabs, column names in any case, currency signs and blank rows. A script totals the amounts per category and checks them against our rules: hotels up to £150.00 a night, meals up to £40.00 a day, rail and taxis are allowed, and anything else, such as a minibar, is never allowed. Each hotel row is one night. If everything passes, show an approval message with the totals. Otherwise show a table of what failed and why, then have an LLM write a short, friendly note to the user about what to change. If the file can't be read, list every problem row in one message.

3. Check the answers in the form it shows, and send it.
4. When the workflow appears, choose **Run test**, and upload each of the [sample claims](Sample%20files/Expense%20claim/Sample%20claims) in turn. The first should be approved, the second refused, and the third can't be read.

You can edit the result by hand, or ask the assistant for changes. An AI writes the workflow, so check it before you rely on it.

The other folders in [Sample files](Sample%20files) go with more prompts in the written guide. The expense policy, supplier assessment and contract prompts there need Dedoctive's knowledge model, which the Developer Edition doesn't include. All the companies and people in the files are fictional.

## Try the tutorials

These show you how to build each kind of step yourself.

Follow them in the written guide, [Dedoctive Tutorials.pdf](Dedoctive%20Tutorials.pdf), or watch the videos:

| Tutorial | What it shows | Video |
| --- | --- | --- |
| 1 | Create and run a first workflow | [Watch](https://www.youtube.com/watch?v=flsTmaGJJzg&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 2 | Ask for input with a form | [Watch](https://www.youtube.com/watch?v=K8aAWxwe0bI&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 3 | AI agents that choose their own tools | [Watch](https://www.youtube.com/watch?v=BOhIJWSWYR4&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 4 | Call a tool directly | [Watch](https://www.youtube.com/watch?v=mQsY5evcUN0&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 5 | Sub-workflows in the same file | [Watch](https://www.youtube.com/watch?v=5mbfVOtq5jw&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 6 | Run another workflow | [Watch](https://www.youtube.com/watch?v=ojEVZqS10FQ&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 7 | Let an AI agent write forms and run workflows | [Watch](https://www.youtube.com/watch?v=iCvpL15Hllk&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 8 | Fill in a form from a script | [Watch](https://www.youtube.com/watch?v=RH8EKG-zPrc&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 9 | Rerun only what changed | [Watch](https://www.youtube.com/watch?v=xoM7-Npgano&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 10 | Shared data and parallel paths | [Watch](https://www.youtube.com/watch?v=oqzOIFH0bxM&list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu) |
| 11 | Use a public tool server | |
| 12 | Call a tool and an AI agent at the same time | |
| 13 | A trip planner: policy check, manager's approval, AI research and a review loop. It is called TripPlanner in the library | |

The finished workflows are already in Designer's library: choose **Open from the library**, then a tutorial. Tutorials 3, 7, 12 and 13 have AI steps, so they need an API key. The others run without one.

Some use other companies' services, so they need internet access and their results change:

- **Tutorials 3, 4, 7 and 11** use DeepWiki, which is free.
- **Tutorial 12** searches Google Maps, so it also needs a Google Maps key. Google's free [Maps Demo Key](https://developers.google.com/maps/demo-key) is meant for trying it. Add this line to `.env` and run `docker compose up -d --wait`: `SERVER_KEYS={'GOOGLE_MAPS_MCP_URL':'https://mapstools.googleapis.com/mcp?key=your-key'}`. Without the key, it stops with an error about `googleMaps` as it starts.
- **Tutorial 13** searches for flights and hotels with Autonomad, and books nothing. Autonomad limits how often you can search for flights. If none are found, wait a minute, then reject the itinerary to search again.

You can change a tutorial freely, as Designer saves your changes as your own draft.

## Run a workflow from your own code

Your own program can start a published workflow, answer its forms and use the result. [Sample code](Sample%20code) has a small Python and a JavaScript example that run Tutorial-2, with nothing to install and no API key. A third makes a workflow an agent in a program built with Google's Agent Development Kit.

## Your work

- **Where it is kept:** drafts, published workflows and run history are in a Docker volume named `dedoctive-data`. They stay when you stop, update or remove the container. `docker volume rm dedoctive-data` deletes them for good, as does `docker compose down --volumes`.
- **Keeping copies:** Designer can also save a workflow into a folder on your computer, or download it.
- **Keep it private:** the volume holds any API keys you enter on the Models page, encrypted, and the secret that unlocks them. Protect a backup of it as you would a password.

| To | Run |
| --- | --- |
| Stop it | `docker compose stop` |
| Start it again, or apply a change to `.env` | `docker compose up -d --wait` |
| Update to the latest version | `docker compose pull`, then `docker compose up -d --wait` |
| See its log | `docker compose logs` |

## Let others use it

Without sign-in, only a browser on the same computer can use Dedoctive. For up to three people to use one installation, set up sign-in with Google:

1. In [Google Cloud](https://console.cloud.google.com/apis/credentials), create an OAuth client of the type "Web application". Its authorised redirect addresses are Designer's address and Dedoctive UI's address, each followed by `/login/google`.
2. In `.env`, set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` to the client's, and `ROOT_USER` to your own Google address. You sign in first, as the admin, and add the others.
3. To use it from other computers, put a web server with HTTPS in front of each port, and set `DESIGNER_URL` and `FRONTEND_URL` to the addresses people will open. Google accepts addresses without HTTPS only for `localhost`.

Work done before you set up sign-in belongs to the local user, not to you. Download it from Designer first, then open it and save it again once you have signed in.

## If you used the earlier Developer Edition

- This version uses the same port, so stop the old one first: `docker stop dedoctive-developer-edition`.
- Workflows you saved in the old `Workflows` folder still work. Keep that folder, and open them with **Application folder** in Designer. This version has no such folder, as its tutorials are in Designer's library.
- Workflows you published are inside the old container. Before you remove it, start it again and save each one to a folder from its Designer.
- Your old `.env` needs `ACCEPT_LICENSE=yes`. Remove `ROOT_USER` unless you set up sign-in.

## Report Issues

If you should find an issue please log it [here](https://github.com/Dedoctive/DedoctiveDeveloperEdition/issues)

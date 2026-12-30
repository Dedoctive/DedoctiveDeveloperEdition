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
- [Setup and tutorial videos](https://www.youtube.com/playlist?list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu)
- [Dedoctive website](https://dedoctive.ai/)

## What you get

One Docker image with everything you need to design, test and use workflows on your own computer:
- **Dedoctive Designer**, where you design, run and debug workflows.
- **Dedoctive UI**, where people use the workflows you publish.
- **Dedoctive Deduction**, the server that runs them.
- **Dedoctive-Creator**, a workflow that writes workflows from your description.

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
- Have an API key from at least one model provider: [Anthropic](https://console.anthropic.com/), [OpenAI](https://platform.openai.com/), [Google Gemini](https://aistudio.google.com/) or [Mistral](https://console.mistral.ai/). The provider charges you for what your workflows use.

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

## Try the tutorials

The guide is [Dedoctive Tutorials.pdf](Dedoctive%20Tutorials.pdf), and there are [videos](https://www.youtube.com/playlist?list=PLIqRgfm8ie6vtgXVbMGYLA4xRyeowNTYu). The finished workflows are in the `Workflows` folder. To add them all to Designer's library, run:

```
docker compose exec -e DEDUCTION_PATH=../workflows dedoctive python -m installation.start run src.services.applicationStore publish
```

Then choose **Open from the library** in Designer. Tutorials 6 and 7.1 run other tutorials, so they need this step.

To open one without adding it to the library, choose **Application folder** in Designer, then its folder in `Workflows`.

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
- Workflows you saved in the `Workflows` folder still work. Open them with **Application folder**.
- Workflows you published are inside the old container. Before you remove it, start it again and save each one to a folder from its Designer.
- Your old `.env` needs `ACCEPT_LICENSE=yes`. Remove `ROOT_USER` unless you set up sign-in.

## Report Issues

If you should find an issue please log it [here](https://github.com/Dedoctive/DedoctiveDeveloperEdition/issues)

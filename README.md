<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Sri Venkateswaran Srinivasan, Computer Science and Engineering, Sri Krishna College of Technology">
</picture>

**[Resume (PDF)](assets/Sri_Venkateswaran_Resume.pdf)** &nbsp;/&nbsp; [LinkedIn](https://www.linkedin.com/in/srivenkateswaransrinivasan) &nbsp;/&nbsp; [Email](mailto:srivenkateswaran6002@gmail.com) &nbsp;/&nbsp; [Coursera](https://www.coursera.org/learner/srivenkateswaran6002)

I'm a computer science undergraduate who builds and deploys web applications, backend APIs and AI pipelines.

## At a glance

| | |
|---|---|
| **Studying** | B.E. Computer Science and Engineering, class of 2028 |
| **Shipped** | Three projects deployed on Vercel, Render and Railway |
| **Full stack** | Next.js and React frontends, Django REST APIs, PostgreSQL |
| **Applied AI** | Two-agent video analysis pipeline for kitchen hygiene |
| **Certified** | React, AWS networking, MongoDB AI and RAG, Python for data science |

## Selected work

### AI Kitchen Monitoring System

Video-based hygiene monitoring for restaurant kitchens. A two-agent pipeline reviews extracted footage, sends Telegram alerts and shows AI-verified badges in a React frontend.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kitchen-dark.svg">
  <img src="assets/kitchen-light.svg" width="100%" alt="Pipeline: video, extraction, Inspector agent, Unified Judge agent, then alerts, logs and dashboard">
</picture>

`Python` `OpenCV` `FFmpeg` `Groq` `React` `PostgreSQL`

### Event Management System

Full-stack app where users create, manage and search their own events. Token authentication and validated, user-scoped CRUD APIs keep each user to their own data.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/events-dark.svg">
  <img src="assets/events-light.svg" width="100%" alt="Next.js on Vercel, Django REST Framework on Railway, PostgreSQL on Render">
</picture>

`Next.js` `React` `Tailwind CSS` `Django REST Framework` `PostgreSQL`

### Telegram Bot for YouTube

Downloads video or audio from a URL in a choice of formats and resolutions. Deployed on Render.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/bot-dark.svg">
  <img src="assets/bot-light.svg" width="100%" alt="URL, async handlers, yt-dlp, split upload">
</picture>

<details>
<summary>How it works</summary>

- Async/await handlers (python-telegram-bot v20+) keep each user's session separate and concurrent
- yt-dlp supplies the available formats and resolutions for each URL
- Large files are split into parts before upload

</details>

`Python` `python-telegram-bot` `yt-dlp`

### Movie Search Application

Keyword search over TMDB with ratings and posters, using React Context for state. Home page data fetch has a P50 latency of 228 ms. Deployed on Vercel.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/movie-dark.svg">
  <img src="assets/movie-light.svg" width="100%" alt="React search, React Context, TMDB API">
</picture>

<details>
<summary>How it works</summary>

- React Context manages shared state
- TMDB API provides metadata, ratings and posters
- API keys are supplied through Vite environment variables

</details>

`React` `JavaScript` `TMDB API` `Vite`

## Toolbox

| Area | Tools |
|---|---|
| Languages | C, C++, Python, Java, JavaScript, TypeScript |
| Web | HTML, CSS, Bootstrap, React, React Router, Next.js, Tailwind CSS |
| Backend | Spring Boot, Spring Data JPA, Django |
| Databases | PostgreSQL, MySQL, MongoDB |
| Infrastructure | Linux, Docker, Git, GitHub, GitLab, AWS, Vercel, Railway, Render |
| Foundations | Data structures, algorithms, object-oriented programming |

## Certifications

- Frontend Developer (React), HackerRank
- AI Agents with MongoDB, RAG with MongoDB, and Vector Search Fundamentals, MongoDB Academy
- AWS Networking Basics, AWS Training and Certification
- Python for Data Science (Elite), NPTEL, IIT Madras
- Selenium 101: Web Automation, LambdaTest

## A year of commits, in 3D

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contrib-dark.svg">
  <img src="assets/contrib-light.svg" width="100%" alt="3D chart of GitHub contributions over the last year">
</picture>

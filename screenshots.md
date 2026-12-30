# AstralSurge OS screenshots

A visual tour of the app. The images use the built-in demo workspace (**Continue with demo** on first launch) and a few sample notes, so no personal data appears.

**Jump to:** [First launch](#first-launch) · [Daily use](#daily-use) · [Money](#money) · [Life and health](#life-and-health) · [Learn and make](#learn-and-make) · [Data and settings](#data-and-settings) · [Themes](#themes) · [Phone](#phone) · [Updating these images](#updating-these-images)

## First launch

Accept the privacy notice and terms, then explore the demo or start an empty workspace.

![First launch screen with the privacy acknowledgement and the demo and new workspace options](docs/screenshots/welcome.webp)

## Daily use

### Today

Quick capture, the day at a glance, and the morning check-in.

![Today page with the capture box, day timeline and open task count](docs/screenshots/today.webp)

### Work

Tasks sorted into Inbox, To Do, In Progress and Completed.

![Work board showing three tasks in the To Do tab](docs/screenshots/work.webp)

Select **Inspect** on a task to see its subtasks and actions.

![Task details with three subtasks and the Focus, Complete, Edit and Delete buttons](docs/screenshots/task-details.webp)

### Focus

A countdown for one task at a time.

![Focus page with a session running for the current task](docs/screenshots/focus.webp)

### Plan

The day in hourly blocks, with free time and auto plan alongside.

![Plan page with a timeline of blocks and the free time panel](docs/screenshots/plan.webp)

| Calendar | Reminders |
|---|---|
| ![Calendar page showing December 2026](docs/screenshots/calendar.webp) | ![Reminders page with a list of active reminders and snooze buttons](docs/screenshots/reminders.webp) |

| Goals | Progress |
|---|---|
| ![Goals page with a goal, its milestones and linked tasks](docs/screenshots/goals.webp) | ![Progress page with the weekly review, level and streak](docs/screenshots/progress.webp) |

## Money

### Overview

Income, spending, recurring costs and upcoming bills.

![Money page with income, spending and upcoming bills](docs/screenshots/money.webp)

### Loans

Compare a loan with and without prepaying.

![Loan example comparing interest and repayment time with and without a prepayment](docs/screenshots/loans.webp)

| Invest planner | Split costs |
|---|---|
| ![Invest planner with sliders and the projected value](docs/screenshots/invest.webp) | ![Split page with one shared expense group](docs/screenshots/split.webp) |

## Life and health

| Habits and workouts | Meditate |
|---|---|
| ![Habits page with streak grids and workout history](docs/screenshots/habits.webp) | ![Meditate page with breathing and body scan sessions](docs/screenshots/meditate.webp) |

| Food and diet notes | Dog training |
|---|---|
| ![Diet page with searchable food cards](docs/screenshots/diet.webp) | ![Dog training skill with step-by-step instructions](docs/screenshots/dog-training.webp) |

## Learn and make

| Study | Flashcards |
|---|---|
| ![Study page listing the study modules](docs/screenshots/study.webp) | ![Flashcard browser for the System Design Quest module](docs/screenshots/flashcards.webp) |

| Piano and guitar | Night sky |
|---|---|
| ![Instruments page with an on-screen piano](docs/screenshots/instruments.webp) | ![Simulated night sky with the Moon, Venus, Mars and Jupiter labelled](docs/screenshots/night-sky.webp) |

## Data and settings

### Vault

Snapshots, trash and optional encryption. Data stays in the browser.

![Vault page with daily snapshots, trash and the encryption panel](docs/screenshots/vault.webp)

| Notes and history | Settings |
|---|---|
| ![Memory page with notes and a history list](docs/screenshots/notes.webp) | ![Settings page with the backup and restore group open](docs/screenshots/settings.webp) |

### More

Every other tool, grouped by purpose.

![More page with tools grouped into expandable sections](docs/screenshots/more.webp)

## Themes

Six of the themes in **Settings → Look**. These were taken with **Ambient atmosphere** set to **Off**. The other images on this page use the default look.

| Dark | Light |
|---|---|
| ![Today page in the Dark theme](docs/screenshots/theme-dark.webp) | ![Today page in the Light theme](docs/screenshots/theme-light.webp) |

| Paper | Glacier |
|---|---|
| ![Today page in the Paper theme](docs/screenshots/theme-paper.webp) | ![Today page in the Glacier theme](docs/screenshots/theme-glacier.webp) |

| Ocean | Sakura |
|---|---|
| ![Today page in the Ocean theme](docs/screenshots/theme-ocean.webp) | ![Today page in the Sakura theme](docs/screenshots/theme-sakura.webp) |

## Phone

Captured at 390 × 844 in desktop Chromium's phone emulation, not on a real device.

| Today | Work | Plan |
|---|---|---|
| ![Today page on a phone](docs/screenshots/phone-today.webp) | ![Work board on a phone](docs/screenshots/phone-work.webp) | ![Plan page on a phone](docs/screenshots/phone-plan.webp) |

| Habits | Money | Minimal mode |
|---|---|---|
| ![Habits page on a phone](docs/screenshots/phone-habits.webp) | ![Money page on a phone](docs/screenshots/phone-money.webp) | ![Minimal mode on a phone with three short notes and their timers](docs/screenshots/phone-minimal.webp) |

## Updating these images

1. From the repository root, run `python3 -m http.server 8765`.
2. Open `http://127.0.0.1:8765/index.html` in a private window and choose **Continue with demo**.
3. Set the window to 1280 × 800 for desktop, or 390 × 844 for phone.
4. Save each capture as WebP in `docs/screenshots/` under its existing file name, so the links here keep working.

Use demo data only. Never commit a capture of a real workspace.

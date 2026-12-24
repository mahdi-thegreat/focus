# Product

<!-- impeccable:product-schema 1 -->

## Register

product

## Platform

web

## Users

One person: the owner. A Persian speaker who plans, tracks and reviews their own days and personal affairs in this app. It is not a product for other people, so there is no onboarding, team or marketing work to design for.

## Product Purpose

FOCUS (فوکوس) is a personal planner built around one loop:

1. **مشارطه**: set the terms, plan the time.
2. **مراقبه**: watch yourself live, record what is really happening.
3. **محاسبه**: take account afterwards, compare plan with reality.

Alongside the loop it holds projects (پروژه‌ها) and personal matters that are not projects (پرونده‌ها). Success is the owner wanting to come back every day and closing the loop.

## معاش (work)

The owner's direction, not built yet. The current app still has a kanban per project.

- Their work does not fit a usual kanban or task manager. Many tiny tasks across projects and events stay ongoing, often with nothing to "finish" and put in a done column, and many have the same or very similar names.
- A project is mainly a tag on a task or event. Each project reads as a cloud or mind map, not a kanban.
- Tasks and events are followed through constant updates written under each one.
- A task or event may have a small kanban of its own.
- The goal is not to count completed tasks. It is to keep track of the work and how much is being done, and to not forget things.
- The day is split into four parts, and معاش is one of them.

## Positioning

Planning, live recording and review sit in one place and are compared against each other: what was planned in مشارطه versus what really happened in مراقبه, judged in محاسبه. This is one of the things that sets it apart, not the only one.

## Operating Context

- Tabs: مراقبه (today, default), مشارطه (planner calendar and habits), محاسبه (day review, week, project totals), پروژه‌ها, پرونده‌ها, بایگانی.
- Daily use is the website with sign-in, mostly on a computer. The phone is for adding quick updates. Changes from several devices are merged.
- The same code also runs as a Claude artifact.

## Capabilities and Constraints

- Today: planner blocks, real-time work entries, habits, up to 5 active projects with a kanban each, files (پرونده) with hashtags, follow-up dates and a news timeline, JSON backup and restore.
- Only the end time of a work entry is editable.
- A single `index.html`, plain HTML/CSS/JS, no build step. `localStorage` is the offline cache; Supabase syncs the website version.
- Persian, right-to-left, Jalali calendar.

## Evidence on Hand

- The app itself (`index.html`) and design samples with made-up data in `previews/`.
- The owner's real data is not in the repository. Do not invent it or present sample data as real.

## Brand Personality

Practical first, and attractive enough to pull the owner back. The visual direction is not decided: a retro style (yellow rail, thin black outlines, hard shadows) has been mocked up and is waiting for feedback. The live app still uses the calm light/dark design in `index.html`.

## Brand Commitments

Name: FOCUS (فوکوس). Type: Vazirmatn. Light and dark themes.

## Anti-references

- A redesign of مراقبه nobody asked for. A full one was rejected (`previews/moraqebe-redesign-rejected.html`).

## Design Principles

1. The مشارطه → مراقبه → محاسبه loop is the backbone. A screen or feature should serve one of its steps or stay out of their way.
2. Designed for exactly one user. Prefer their real habits over general-purpose options.
3. Record reality honestly: a time entry starts at the real moment it was started.
4. Do only what was asked. Agree on a spec before changing the app.

## Open Questions

- Visual direction (current design or the retro mockups).
- معاش: how the direction below looks on screen. It is being designed and is not built.
- What else sets FOCUS apart besides plan-versus-reality.
- Accessibility needs beyond sensible defaults have not been stated.

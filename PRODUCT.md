# Product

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

## Brand Personality

Practical first, and attractive enough to pull the owner back. The visual direction is not decided: a retro style (yellow rail, thin black outlines, hard shadows) has been mocked up and is waiting for feedback. The live app still uses the calm light/dark design in `index.html`.

## Anti-references

- A redesign of مراقبه nobody asked for. A full one was rejected (`previews/moraqebe-redesign-rejected.html`).

## Design Principles

1. The مشارطه → مراقبه → محاسبه loop is the backbone. A screen or feature should serve one of its steps or stay out of their way.
2. Designed for exactly one user. Prefer their real habits over general-purpose options.
3. Record reality honestly: a time entry starts at the real moment it was started.
4. Do only what was asked. Agree on a spec before changing the app.

## Constraints

- Persian, right-to-left, Jalali calendar, Vazirmatn. Light and dark themes.
- A single `index.html`, plain HTML/CSS/JS, no build step.
- Runs as a Claude artifact and as a website with Supabase sync; `localStorage` is the offline cache.

## Open Questions

- Visual direction (current design or the retro mockups).
- معاش: the proposal is that projects lose their own kanban, a project holds a "ابر کار" (cloud of tasks), and each task has its own kanban, follow-ups and notes. Not confirmed or built.
- Accessibility needs beyond sensible defaults have not been stated.

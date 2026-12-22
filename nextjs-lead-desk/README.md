# Lead Desk — Next.js

A responsive lead management dashboard built with Next.js App Router, React, and TypeScript.

## Features

- Dashboard summary cards for total, new, qualified, and converted leads.
- Add leads with client-side validation.
- Search by contact name, email, or company.
- Filter by pipeline status.
- Update lead status and delete records.
- Persists browser-side changes with localStorage.
- Responsive layout for desktop and mobile.

## Requirements

- Node.js 20.9+
- npm

## Run locally

```bash
npm install
npm run dev
```

Open http://localhost:3000.

## Production build check

```bash
npm run build
```

## Architecture

- Next.js App Router
- React client component for interactive lead management
- TypeScript types for lead records and status values
- CSS modules are not required; global responsive styles live in `app/globals.css`

## Data and deployment

This version stores records in the current browser using localStorage. Data is not synchronized across devices and there is no server database, authentication, or multi-user access. A production deployment should add server-side persistence, authorization, input validation on the server, and operational monitoring before handling real customer data.

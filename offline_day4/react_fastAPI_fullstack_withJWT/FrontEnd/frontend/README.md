# Employee Management Frontend

React 19 single-page application built with Vite. It provides registration and login, a protected dashboard, employee records, and an admin user view.

## Run locally

The FastAPI backend must be running at `http://localhost:8000`. Start it using the instructions in the repository [README](../../README.md), then run:

```sh
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

## Scripts

- `npm run dev` starts the Vite development server.
- `npm run lint` checks the frontend with ESLint.
- `npm run build` creates the production bundle in `dist/`.
- `npm run preview` serves the production bundle locally.

The API base URL is currently configured in `src/api.js` as `http://localhost:8000`.
# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.

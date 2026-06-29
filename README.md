# MGA Quant - Core API

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Node.js Version](https://img.shields.io/badge/node-%3E%3D_18.0.0-purple.svg)](https://nodejs.org/)

A simple, lightweight backend API built to parse Excel spreadsheet records and serve them as JSON endpoints to the front-end dashboard.

**Note:** This project uses entirely **mock / simulated data** for development and testing purposes. No real business or DOT tracking datasets are used or stored.

---

## Features

* **Excel Data Parser:** Reads dummy `.xlsx` or `.csv` files locally and dynamically.
* **DOT Filter Endpoint:** Fast search setup to mimic looking up US DOT numbers or company names.
* **Frontend Ready:** Easily connects with the React + Vite frontend workspace.

---

## Directory Structure

```text
mga_quant_core/
├── src/
│   ├── data/           # Contains mock Excel sheets (.xlsx)
│   ├── routes/         # Simple API endpoints
│   └── server.js       # Core API server entry point
├── package.json        # Project dependencies
├── pnpm-lock.yaml      # pnpm lockfile
└── README.md           # Documentation
```

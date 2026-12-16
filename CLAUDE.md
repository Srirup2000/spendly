# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

The Expense Tracker is a Flask-based web application designed for managing personal finances through expense logging, category tracking, and analytics visualization. It serves both as an authentication portal and core finance management system.

## Technology Stack

- **Backend:** Python 3.12+, Flask web framework, SQLAlchemy ORM, SQLite
- **Frontend:** Jinja2 templating with HTML5 semantics, modern CSS (CSS variables, flexbox, grid)
- **Authentication:** JWT-based session management with bcrypt password hashing
- **Data Storage:** SQLite database with structured schema for users, expenses, and categories

## Development Commands

### Running the Application

```bash
python -m flask run --debug        # Start development server with debug mode
python -m flask run --debug --host=0.0.0.0  # Run in production bind mode
python -m flask db upgrade          # Apply database migrations
python -m flask db downgrade         # Roll back the last migration
```

### Testing

```bash
pytest                             # Run pytest format tests (Flask test client)
python -m unittest discover         # Run Python unittest suite
```

## File Structure

- **app/** - Backend application code including views, forms, and models
- **templates/** - Jinja2 templates (landing.html, base.html, register.html, index.html)
- **static/css/ - Stylesheets with responsive design and theming support

## Common Tasks

### User Management

- Register users with email verification or session tokens
- Validate credentials against bcrypt hashed passwords
- Manage login sessions with secure JWT tokens

### Finance Views

- Display expenses by date and category with analytics
- Filter and categorize transactions
- Track spending patterns over time

## Code Review Priorities

1. **Authentication Security:** Ensure proper bcrypt usage, secure session tokens, CSRF protection
2. **Database Migrations:** Follow Flask-Migrate conventions with rollback procedures
3. **Responsive Design:** Maintain 16px+ side gutter on mobile for safe-area insets
4. **Theming:** Define CSS tokens for all three states (light, dark, system)

## Git Conventions

- All commits should end with: `Co-Authored-By: Claude Code <noreply@anthropic.com>`
- PR descriptions must include: `🤖 Generated with [Claude Code](https://claude.com/claude-code)`

## Security Considerations

- Passwords hashed using bcrypt (salt by default)
- JWT tokens use secure secrets from environment variables
- All form submissions require CSRF token validation
- Sensitive data never stored in frontend templates or client-side code

## Design System

- **Typography:** Inter for body text, Space Grotesk for headings
- **Color Theme:** CSS custom properties supporting light and dark modes
- **Responsive Design:** Mobile-first with minimum 16px side gutter

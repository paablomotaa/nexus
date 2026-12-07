# NEXUS

**AI-powered Worldbuilding & Narrative Platform**

NEXUS is a web platform designed for writers and worldbuilders who want to create, organize and expand fictional universes with the assistance of artificial intelligence.

The platform provides a structured environment to manage characters, locations, factions, lore and timelines, while using AI to generate ideas, retrieve universe knowledge and identify narrative inconsistencies.

## Core Principles

- **Human authorship:** The user always owns and controls their fictional universe.
- **AI-assisted creativity:** AI proposes content and ideas, but never changes canonical information without user approval.
- **Consistency:** Universe information is organized and connected to help maintain narrative coherence.
- **Modularity:** The architecture is designed to support future extensions and AI providers.

## Planned Features

- User authentication and private workspaces.
- Fictional universe management.
- Character, location and faction editors.
- Lore and knowledge management.
- Custom timelines and events.
- Context-aware AI assistant.
- AI-generated content proposals.
- Narrative consistency analysis.
- Source-aware AI responses.

## Technology Stack

| Area | Technology |
|---|---|
| Frontend | Next.js, React, TypeScript, Tailwind CSS |
| Backend | Python, FastAPI |
| Database | PostgreSQL, pgvector |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| AI provider | Google Gemini |
| AI orchestration | LangGraph |
| Infrastructure | Docker, Docker Compose |
| Testing | Pytest |

## Architecture

NEXUS follows a modular monolithic architecture with separate frontend and backend applications.

The relational database is the source of truth for canonical universe data. Vector search is used as a retrieval mechanism for AI context, not as a replacement for structured data.

## Project Status

NEXUS is currently in its initial setup and architecture phase. Features and components will be implemented incrementally.

## Development

Development instructions, architecture decisions, requirements and the roadmap are documented in the `docs/` directory.

## License

This project is currently under development. A license will be selected before public distribution.

# NEXUS - Functional Requirements

## 1. Project Overview

NEXUS is an AI-powered worldbuilding platform for writers and creators of fictional universes.

The platform allows users to manage fictional worlds and their narrative elements while receiving contextual assistance from AI.

## 2. Target Users

- Writers.
- Authors of fictional universes.
- Worldbuilding enthusiasts.
- Narrative creators.

## 3. Functional Requirements

### 3.1. Authentication and Users

- User registration.
- User login and logout.
- User profile management.
- Secure session management.
- Private access to each user's universes.
- Password recovery (planned).

### 3.2. Universe Management

- Create, view, edit and delete universes.
- Configure genre, setting and general rules.
- Maintain an independent knowledge base for each universe.
- Search and filter universe content.

### 3.3. Narrative Content

Users must be able to create and manage:

- Characters: biography, personality, goals, abilities and relationships.
- Locations: geography, climate, culture and descriptions.
- Factions: organizations, governments, alliances and conflicts.
- Lore documents: history, mythology, laws and world rules.

Narrative elements must be linkable when appropriate.

### 3.4. Timelines

- Create and manage events.
- Support fictional dates, eras and custom calendars.
- Associate events with characters and locations.
- Display events in chronological order.
- Detect potential timeline inconsistencies (planned).

### 3.5. Artificial Intelligence

- Generate characters, locations and events.
- Provide a contextual chat assistant.
- Retrieve information from the selected universe.
- Maintain useful context between conversations.
- Identify possible contradictions.
- Generate modification proposals.
- Allow users to approve or reject AI proposals.
- Provide references to relevant universe information when possible.

AI-generated information must never become canonical automatically.

### 3.6. Search and Knowledge Retrieval

- Search universe documents and narrative information.
- Retrieve relevant context for AI requests.
- Isolate retrieval by universe and user permissions.
- Combine semantic retrieval with text search in future iterations.

## 4. Non-Functional Requirements

### Security
- Secure password hashing.
- Authentication and authorization.
- Resource ownership validation.
- Protection of API credentials and secrets.
- Isolation of private universe data.

### Performance
- Efficient database queries.
- Pagination for large collections.
- Controlled AI request limits.
- Streaming AI responses where appropriate.

### Maintainability
- Modular architecture.
- Clear separation of responsibilities.
- Automated tests.
- Version-controlled database migrations.
- Updated technical documentation.

### Usability
- Responsive web interface.
- Clear content organization.
- Simple editing workflows.
- Transparent AI suggestions and approval processes.

## 5. MVP Scope

The initial version will focus on:

- Authentication.
- Universe management.
- Characters, locations and factions.
- Lore documents.
- Basic timeline management.
- Gemini integration.
- Contextual AI chat.
- Structured AI content generation.

Advanced consistency analysis and approval workflows will be introduced progressively.

## 6. Out of Scope

The following features are not part of the initial MVP:

- Real-time collaboration.
- Voice interaction.
- AI image generation.
- Native mobile applications.
- Marketplace.
- Subscription and payment management.
- Autonomous AI characters interacting with each other.

## 7. Product Constraints

- Universes are private and individually managed in the MVP.
- Gemini is the initial AI provider.
- AI providers must be replaceable through an abstraction layer.
- PostgreSQL is the source of truth for canonical data.
- AI-generated modifications require human approval.

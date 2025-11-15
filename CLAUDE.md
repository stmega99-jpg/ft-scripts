# CLAUDE.md - AI Assistant Guide for ft-scripts

## Repository Overview

**Repository:** ft-scripts
**Status:** New/Empty Repository
**Last Updated:** 2025-11-15

This document serves as a comprehensive guide for AI assistants working on this codebase. It documents the project structure, development workflows, conventions, and best practices.

---

## Current State

This repository is currently empty and awaiting initial development. This document will be updated as the project evolves.

---

## Project Structure

```
ft-scripts/
├── .git/              # Git repository metadata
└── CLAUDE.md          # This file
```

### Expected Structure (To Be Implemented)

```
ft-scripts/
├── src/               # Source code
├── tests/             # Test files
├── docs/              # Documentation
├── scripts/           # Utility scripts
├── .gitignore         # Git ignore rules
├── README.md          # Project documentation
├── package.json       # Node.js dependencies (if applicable)
└── CLAUDE.md          # AI assistant guide
```

---

## Development Workflows

### Branch Strategy

- **Main Branch:** TBD (typically `main` or `master`)
- **Feature Branches:** Use descriptive names like `feature/add-user-auth` or `fix/login-bug`
- **AI Assistant Branches:** Follow the pattern `claude/claude-md-<session-id>`

### Git Workflow

1. **Starting Work:**
   ```bash
   git fetch origin
   git checkout -b feature/your-feature-name
   ```

2. **Making Changes:**
   ```bash
   git add .
   git commit -m "Clear, descriptive commit message"
   ```

3. **Pushing Changes:**
   ```bash
   git push -u origin <branch-name>
   ```

### Commit Message Conventions

Follow these guidelines for commit messages:

- **Format:** `<type>: <subject>`
- **Types:**
  - `feat:` New feature
  - `fix:` Bug fix
  - `docs:` Documentation changes
  - `style:` Code style changes (formatting, etc.)
  - `refactor:` Code refactoring
  - `test:` Adding or updating tests
  - `chore:` Maintenance tasks

**Examples:**
```
feat: add user authentication module
fix: resolve null pointer in login handler
docs: update API documentation
refactor: simplify error handling logic
```

---

## Code Conventions

### General Guidelines

1. **Code Quality:**
   - Write clean, readable code
   - Follow consistent naming conventions
   - Add comments for complex logic
   - Avoid code duplication

2. **Error Handling:**
   - Always handle errors gracefully
   - Provide meaningful error messages
   - Log errors appropriately

3. **Security:**
   - Never commit sensitive data (API keys, passwords, etc.)
   - Validate all user inputs
   - Follow security best practices (avoid XSS, SQL injection, etc.)

### Language-Specific Conventions

#### JavaScript/TypeScript
- Use `const` by default, `let` when reassignment is needed
- Prefer arrow functions for callbacks
- Use async/await over callbacks
- Follow ESLint configuration (when added)

#### Python
- Follow PEP 8 style guide
- Use type hints for function signatures
- Document functions with docstrings
- Use virtual environments for dependencies

---

## Testing Strategy

### Test Types

1. **Unit Tests:** Test individual functions/modules
2. **Integration Tests:** Test component interactions
3. **End-to-End Tests:** Test complete workflows

### Running Tests

```bash
# Commands will be added once testing framework is set up
npm test        # or
pytest          # or
# other test command
```

---

## Documentation Requirements

### Code Documentation

- Document all public APIs
- Add inline comments for complex logic
- Keep documentation up-to-date with code changes

### Project Documentation

- **README.md:** Project overview, setup instructions, usage examples
- **API.md:** API endpoint documentation (if applicable)
- **CONTRIBUTING.md:** Contribution guidelines (if needed)

---

## Dependencies and Tools

### Package Management

- To be determined based on project language/framework
- Common options: npm/yarn (JavaScript), pip/poetry (Python), cargo (Rust)

### Development Tools

- **Version Control:** Git
- **Code Editor:** Any (VS Code, Vim, IntelliJ, etc.)
- **CI/CD:** To be configured

---

## AI Assistant Guidelines

### When Working on This Repository

1. **Always Read First:**
   - Use Read/Grep/Glob tools to understand existing code
   - Don't make assumptions about project structure
   - Check for existing patterns and conventions

2. **Task Management:**
   - Use TodoWrite tool for multi-step tasks
   - Track progress and mark tasks as completed
   - Keep user informed of progress

3. **Code Changes:**
   - Prefer Edit tool over Write for existing files
   - Maintain consistent code style
   - Test changes when possible
   - Commit with clear messages

4. **Git Operations:**
   - Always work on the designated branch
   - Use `git push -u origin <branch-name>` for pushing
   - Never force push to main/master without explicit permission
   - Retry network operations with exponential backoff if needed

5. **Security:**
   - Never commit secrets or sensitive data
   - Validate inputs to prevent injection attacks
   - Follow OWASP top 10 guidelines

6. **Communication:**
   - Be concise and clear
   - Avoid unnecessary emojis unless requested
   - Focus on facts and technical accuracy
   - Ask for clarification when requirements are ambiguous

### Common Tasks

#### Setting Up the Project

1. Clone the repository
2. Install dependencies (once defined)
3. Configure environment variables (if needed)
4. Run initial tests

#### Adding a New Feature

1. Create a feature branch
2. Implement the feature with tests
3. Update documentation
4. Commit and push changes
5. Create pull request (if applicable)

#### Fixing a Bug

1. Reproduce the bug
2. Write a test that demonstrates the bug
3. Fix the issue
4. Verify the test passes
5. Commit and push the fix

---

## Environment Setup

### Prerequisites

To be determined based on project requirements.

### Configuration

Environment variables and configuration files will be documented here as the project develops.

---

## Troubleshooting

### Common Issues

This section will be populated as common issues are identified.

---

## Resources

### Internal Documentation

- README.md (to be created)
- API documentation (if applicable)
- Architecture diagrams (if applicable)

### External Resources

- Git documentation: https://git-scm.com/doc
- GitHub guides: https://guides.github.com/

---

## Changelog

### 2025-11-15
- Initial CLAUDE.md created
- Repository initialized
- Documented expected structure and conventions

---

## Contact and Support

Repository Owner: stmega99-jpg
Repository: ft-scripts

---

## Notes for Future Updates

As this repository develops, this document should be updated to reflect:

1. **Actual project structure** as directories and files are added
2. **Technology stack** once languages/frameworks are chosen
3. **Build and deployment processes** when established
4. **API documentation** if this becomes a service/library
5. **Team conventions** as development patterns emerge
6. **Known issues and solutions** from real development experience

**AI assistants should update this file whenever:**
- Major structural changes occur
- New conventions are established
- Development workflows change
- Important patterns or practices are identified

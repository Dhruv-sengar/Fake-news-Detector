# Contributing to News Detector

Thank you for your interest in contributing to the News Detector project! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on constructive feedback
- Respect differing viewpoints and experiences

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (OS, Python version, etc.)
   - Screenshots if applicable

### Suggesting Features

1. Check if the feature has been suggested
2. Create a new issue with:
   - Clear description of the feature
   - Use cases and benefits
   - Possible implementation approach

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Write/update tests
5. Ensure all tests pass
6. Update documentation
7. Commit with clear messages
8. Push to your fork
9. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/news-detector.git
cd news-detector

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r app/requirements.txt
pip install -r tests/requirements.txt
cd frontend && npm install

# Run tests
pytest tests/ -v
```

## Code Style

### Python
- Follow PEP 8
- Use Black for formatting: `black app/ data/ tests/`
- Use type hints where appropriate
- Maximum line length: 100 characters
- Docstrings for all functions and classes

### JavaScript/React
- Follow Airbnb style guide
- Use ESLint: `npm run lint`
- Use functional components with hooks
- Meaningful variable and function names

### Commits
- Use conventional commits format
- Examples:
  - `feat: add new prediction endpoint`
  - `fix: resolve CORS issue`
  - `docs: update README with examples`
  - `test: add tests for training module`

## Testing

- Write tests for new features
- Maintain or improve code coverage
- Run tests before submitting PR: `pytest tests/ -v --cov`

## Documentation

- Update README.md for user-facing changes
- Add docstrings for new functions/classes
- Update API documentation if endpoints change
- Include examples for new features

## Questions?

Feel free to open an issue for any questions or clarifications!
